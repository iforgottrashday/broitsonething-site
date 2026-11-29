# Putting broitsonething.com live on GitHub Pages

Do these in order. Keep Wix running until step 6 is done.

## 1. Grab your press kit zips from Wix
On your current press kit page, download **One Thing Logo Files.zip** and **One Thing Press Photos.zip**.
Rename them `One-Thing-Logo-Files.zip` and `One-Thing-Press-Photos.zip` and put both in the `files` folder.
(Delete `PUT-ZIPS-HERE.txt` after.)

## 2. Put the site on GitHub
1. Sign in to GitHub and create a new **public** repository, for example `broitsonething-site`.
2. Click **uploading an existing file**, then drag in *everything inside* this folder (all files and folders, not the folder itself).
3. Click **Commit changes**.

## 3. Turn on GitHub Pages
1. In the repo, go to **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, branch **main**, folder **/ (root)**, then **Save**.
3. Under **Custom domain**, enter `www.broitsonething.com` and **Save**.

## 4. Point GoDaddy at GitHub
In GoDaddy: **My Products → broitsonething.com → DNS**.

- If the domain's **nameservers** point to Wix, change them back to **GoDaddy default** first.
- Delete any existing **A** records for `@` and the **CNAME** for `www` that point to Wix.
- Add these records:

| Type  | Name | Value                         |
|-------|------|-------------------------------|
| A     | @    | 185.199.108.153               |
| A     | @    | 185.199.109.153               |
| A     | @    | 185.199.110.153               |
| A     | @    | 185.199.111.153               |
| CNAME | www  | YOUR-GITHUB-USERNAME.github.io |

Changes can take from a few minutes up to a day.

## 5. Turn on HTTPS
Back in **Settings → Pages**, once the domain check passes, tick **Enforce HTTPS**.

## 6. Tell Google
1. Go to Google Search Console and add `broitsonething.com` as a **Domain** property (it verifies with a GoDaddy DNS record).
2. Under **Sitemaps**, submit `https://www.broitsonething.com/sitemap.xml`.

## 7. Only then: Wix
- The Merch page says "coming soon" until your Etsy shop is live.
- Your images currently load from Wix's servers. **Don't delete the Wix site.** You can drop the paid plan, but keep the site until the images are moved into this repo.

## Things still to swap in
- Etsy shop link (Merch page)
- Surprise MF pre-save link
- Spotify link for Gummy (One Thing Remix)
