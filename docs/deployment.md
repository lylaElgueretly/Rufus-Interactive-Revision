# Deployment

## Option 1: GitHub Pages (a link for students)

1. In the repository on GitHub, open **Settings**, then **Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**, select `main` and `/ (root)`, then **Save**.
3. After a minute or two the page is live at `https://<your-username>.github.io/<repository-name>/`.

GitHub Pages sites are public, and publishing one from a private repository needs a paid GitHub plan. Only publish content you are happy for anyone to see.

Recorded voice clips in `voice/` are picked up automatically when the site is served this way.

## Option 2: the single file

`index.html` works on its own, with the artwork and music built in. Share it through your school's learning platform or shared drive, or copy it onto tablets.

- Open it in the browser itself (Chrome, Edge or Safari), not in a preview window. Preview windows in apps and file viewers often block sound.
- To include recorded voice clips, keep the `voice/` folder next to `index.html`.

## On school tablets

- **Sound starts after the first tap.** Browsers block sound until the user interacts with the page. The music begins when the student taps Story or Report.
- **iPhone and iPad volume.** Apple does not let web pages change volume, so on those devices the music is not lowered while Rufus speaks.
- **Device voices differ.** Without recorded clips, each tablet uses its own voice. Record the clips for a consistent Rufus.
- **Locking or switching apps** pauses the music; it resumes when the student returns.
- **Size.** The page is about 3.8 MB, so the first load on a slow network may take a few seconds.

## Tested

Layout and behaviour were checked in Chrome's engine at laptop, large monitor, iPad (portrait and landscape), iPad mini, Android tablet (portrait and landscape) and phone sizes. It has **not** yet been checked on a physical iPad in Safari; do that before using it with a class.
