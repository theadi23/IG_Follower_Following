from bs4 import BeautifulSoup

def extract_usernames(html_file):
    with open(html_file, "r", encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    usernames = []

    for a in soup.find_all("a", href=True):
        href = a["href"]

        # Only Instagram profile links
        if "instagram.com" not in href:
            continue

        # Skip non-user pages
        if any(x in href for x in ("/explore/", "/stories/", "/p/")):
            continue

        # Extract username from URL
        username = href.split("instagram.com/")[-1]

        # Normalize: remove the _u/ prefix if present
        username = username.replace("_u/", "")

        # Remove trailing slashes and parameters
        username = username.split("/")[0].split("?")[0].strip().lower()

        if username:
            usernames.append(username)

    # Unique usernames only
    return sorted(set(usernames))


# ---- Files ----
followers_file = "followers_1.html"   # People who follow YOU
followings_file = "following.html"     # People YOU follow

followers = extract_usernames(followers_file)
followings = extract_usernames(followings_file)

# ---- Comparison ----
not_following_back = [u for u in followings if u not in followers]
you_dont_follow_back = [u for u in followers if u not in followings]  # optional


# ---- Output ----
with open("not_following_back.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(not_following_back))

with open("you_dont_follow_back.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(you_dont_follow_back))

print("✅ Comparison Complete!")
print("Followers:", len(followers))
print("Following:", len(followings))
print("Not following you back:", len(not_following_back))
print("You don't follow back:", len(you_dont_follow_back))
print("Results saved to not_following_back.txt and you_dont_follow_back.txt")
