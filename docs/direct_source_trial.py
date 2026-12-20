"""One small official API page to a local batch input. No Actor calls or failover."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import urllib.parse
import urllib.request

ACCESS = {
    "x": ("https://api.x.com/2/", "X_BEARER_TOKEN"),
    "reddit": ("https://oauth.reddit.com/", "REDDIT_ACCESS_TOKEN"),
    "tiktok": ("https://open.tiktokapis.com/v2/", "TIKTOK_ACCESS_TOKEN"),
    "youtube": ("https://www.googleapis.com/youtube/v3/", "YOUTUBE_API_KEY"),
}


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def official(service, path, params, body=None):
    base, key = ACCESS[service]
    secret = os.environ.get(key)
    if not secret:
        raise ValueError(f"Accès absent : {key}")
    if service == "reddit" and os.getenv("REDDIT_COMMERCIAL_APPROVED") != "yes":
        raise ValueError("Accord commercial Reddit requis.")
    headers = {"User-Agent": "desktop:om_kh:1.0 (independent-collection)"}
    if service == "youtube":
        headers["X-Goog-Api-Key"] = secret
    else:
        headers["Authorization"] = "Bearer " + secret
    if body is not None:
        headers["Content-Type"] = "application/json"
    url = base + path + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=headers, data=None if body is None else json.dumps(body).encode())
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=20) as response:
        data = json.loads(response.read(2_000_000))
    if data.get("errors") or (data.get("error") and data["error"].get("code") != "ok"):
        raise ValueError("Réponse partielle ou refusée.")
    return data


def utc(value):
    return datetime.fromtimestamp(float(value), timezone.utc).isoformat() if value is not None else None


def handle(value):
    name = value.removeprefix("@")
    if not re.fullmatch(r"[A-Za-z0-9_.-]{1,64}", name) or name in {".", ".."}:
        raise ValueError("Nom de compte invalide.")
    return name


def x_posts(mode, target, get):
    params = {"max_results": 10, "tweet.fields": "created_at,public_metrics,author_id,note_tweet",
              "expansions": "author_id", "user.fields": "username,public_metrics"}
    path = "tweets/search/recent"
    if mode == "x-profile":
        user = get("x", "users/by/username/" + handle(target), {})["data"]
        path = "users/" + str(int(user["id"])) + "/tweets"
    else:
        params["query"] = target
        params["sort_order"] = "recency"
    result = get("x", path, params)
    authors = {u["id"]: u for u in result.get("includes", {}).get("users", [])}
    posts = result.get("data", [])
    if not isinstance(posts, list):
        raise ValueError("Format X inattendu.")
    for tweet in posts:
        author = authors.get(tweet["author_id"], {})
        stats = tweet.get("public_metrics", {})
        yield {"id": tweet["id"], "url": "https://x.com/i/status/" + tweet["id"],
               "author": author.get("username"), "author_followers": author.get("public_metrics", {}).get("followers_count"),
               "text": (tweet.get("note_tweet") or {}).get("text") or tweet["text"],
               "published_at": tweet.get("created_at"), "timestamp": tweet.get("created_at"),
               "replyCount": stats.get("reply_count"), "likeCount": stats.get("like_count"),
               "retweetCount": stats.get("retweet_count"), "quoteCount": stats.get("quote_count")}


def reddit_posts(mode, target, get):
    params = {"raw_json": 1, "limit": 10}
    if mode == "reddit-mentions":
        path = "search"
        params.update(q=target, sort="new", type="link")
    elif mode == "reddit-user":
        path = "user/" + handle(target) + "/submitted"
        params.update(sort="new")
    else:
        path = "r/" + handle(target) + "/new"
    for child in get("reddit", path, params)["data"]["children"]:
        if child.get("kind") != "t3":
            continue
        post = child["data"]
        if post.get("removed_by_category") or post.get("selftext") in ("[removed]", "[deleted]"):
            continue
        yield {"id": post["id"], "kind": "post", "title": post.get("title"),
               "text": post.get("selftext"), "subreddit": post.get("subreddit"),
               "url": "https://www.reddit.com" + post["permalink"], "score": post.get("score"),
               "num_comments": post.get("num_comments"), "published_at": utc(post.get("created_utc"))}


def tiktok_videos(get):
    fields = "id,create_time,title,video_description,share_url,duration,view_count,comment_count,like_count,share_count"
    data = get("tiktok", "video/list/", {"fields": fields}, {"max_count": 10})
    for video in data["data"]["videos"]:
        yield {"id": video["id"], "url": video.get("share_url"), "title": video.get("title"),
               "text": video.get("video_description"), "published_at": utc(video.get("create_time")),
               "views": video.get("view_count"), "comments": video.get("comment_count"),
               "likes": video.get("like_count"), "shares": video.get("share_count"),
               "duration": video.get("duration")}


def youtube_profile(target, get):
    result = get("youtube", "channels", {"part": "snippet,statistics,contentDetails", "forHandle": handle(target)})
    for item in result["items"]:
        stats, snippet = item["statistics"], item["snippet"]
        videos = get("youtube", "playlistItems", {"part": "contentDetails", "maxResults": 1,
                      "playlistId": item["contentDetails"]["relatedPlaylists"]["uploads"]})["items"]
        name = (snippet.get("customUrl") or target).lstrip("@")
        yield {"profile_id": "youtube:" + name, "username": name, "platform": "youtube",
               "followers": None if stats.get("hiddenSubscriberCount") else int(stats["subscriberCount"]),
               "posts_count": int(stats["videoCount"]), "bio": snippet.get("description"),
               "latest_post_id": videos[0]["contentDetails"]["videoId"] if videos else None,
               "url": "https://www.youtube.com/channel/" + item["id"]}


MODES = {"x-profile", "x-keyword", "social", "tiktok-profile", "reddit-user", "reddit-subreddit", "reddit-mentions"}


def collect(mode, target, get=official):
    if mode not in MODES or not target.strip():
        raise ValueError("Mode ou cible invalide.")
    if mode.startswith("x-"):
        source = x_posts(mode, target, get)
    elif mode.startswith("reddit-"):
        source = reddit_posts(mode, target, get)
    elif mode == "social":
        source = youtube_profile(target, get)
    else:
        if target != "me":
            raise ValueError("TikTok limité au compte ayant donné son accord.")
        source = tiktok_videos(get)
    rows = [{k: v for k, v in row.items() if v is not None} for row in source]
    if not rows:
        raise ValueError("Aucun résultat. Import annulé.")
    return {"currentProfiles" if mode == "social" else "currentItems": rows, "monitorEnabled": False}


def from_saved(mode, target, exchanges):
    """Replay authorized API responses in memory. No network fallback."""
    if not isinstance(exchanges, list):
        raise ValueError("Expected a list of responses")
    pending = iter(exchanges)

    def offline(service, path, params, body=None):
        entry = next(pending, None)
        if (not isinstance(entry, dict) or set(entry) != {"service", "path", "response"}
                or entry["service"] != service or entry["path"] != path
                or not isinstance(entry["response"], dict)):
            raise ValueError("Missing or mismatched response")
        return entry["response"]

    batch = collect(mode, target, offline)
    if list(pending):
        raise ValueError("Unexpected additional responses")
    return batch


def merge_batches(batches):
    """Combine pages of the same search. Refuse conflicting snapshots."""
    unique = {}
    kind = None
    for batch in batches:
        key = "currentProfiles" if "currentProfiles" in batch else "currentItems"
        if kind not in (None, key) or not batch.get(key):
            raise ValueError("Incompatible batches")
        kind = key
        for row in batch[key]:
            identity = row.get("profile_id" if key == "currentProfiles" else "id")
            if not isinstance(identity, str) or not identity.strip():
                raise ValueError("Missing identifier")
            if unique.setdefault(identity, row) != row:
                raise ValueError("Conflicting versions of the same record")
    if not unique:
        raise ValueError("No records")
    return {kind: list(unique.values()), "monitorEnabled": False}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=sorted(MODES))
    parser.add_argument("target")
    parser.add_argument("output", type=Path)
    parser.add_argument("--saved", type=Path, nargs="+", help="Local API response files, one per page. Never uses the network.")
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Fichier déjà présent.")
    try:
        if args.saved:
            payload = merge_batches(from_saved(args.mode, args.target,
                json.loads(path.read_text(encoding="utf-8-sig"))) for path in args.saved)
        else:
            payload = collect(args.mode, args.target)
        with args.output.open("x", encoding="utf-8") as file:
            json.dump(payload, file, ensure_ascii=False, indent=2)
    except Exception as error:
        parser.exit(1, f"Collecte interrompue ({type(error).__name__}). Vérifier accès et cible.\n")
