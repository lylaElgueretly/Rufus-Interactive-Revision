# Rufus: Interactive Revision

An interactive revision game for Year 7 English, Term 1.2. Students revise the **narrative build-up** (Kael's Quest) and the **non-chronological report** (The Arctic Fox) with Rufus, an original animated red fox.

> **Get it right and we keep dancing. Get it wrong and I'll stop the music to help.**

Rufus dances while students work. A right answer keeps the music going. A wrong answer makes Rufus press the sound button with his paw, stop the music and help: he highlights the clue in the text, gives a hint and lets the student try again. A second wrong answer shows the right one with a plain-language explanation. At the end, each student can practise only the questions they got wrong.

Designed, written and art-directed by [lylaElgueretly](https://github.com/lylaElgueretly). Artwork generated with Meshy under the author's direction; page built with AI assistance.

## Try it

Open `index.html` in Chrome, Edge or Safari. The page is a single self-contained file (about 3.8 MB), with the artwork and music built in, so it also works offline once downloaded.

On tablets, open the file in the browser itself (not a preview window), and turn the sound up. Browsers only allow sound after the first tap, so the music starts when the student chooses a revision sheet.

## What's inside

| | |
|---|---|
| **Content** | 90 questions: 38 for the story (build-up elements, sensory details, types of shift, movement verbs, conjunctions) and 52 for the report (report elements, technical vocabulary, conjunctions, report phrases, formal vocabulary) |
| **Feedback** | Clue highlighting, hints before answers, a second chance, plain-language explanations, a "Hear it again" button, and a practice round built from each student's mistakes |
| **Sound** | Background music, Rufus's voice (recorded clips or the device's own voice), and a silent mode for quiet classrooms |
| **Devices** | Laptops, iPads and Android tablets in portrait and landscape, fitted to one screen with no scrolling |

## Documentation

- [Teaching approach](docs/teaching-approach.md): the genre-based method behind the resource
- [How it works](docs/how-it-works.md): the student journey, the music rule and the feedback design
- [Customising](docs/customising.md): changing questions, music, voice and artwork
- [Art pipeline](docs/art-pipeline.md): how Rufus was made in Meshy, with every prompt
- [Deployment](docs/deployment.md): publishing with GitHub Pages and using it on school tablets
- [Changes to the revision sheets](docs/changes-to-revision-sheets.md): answer-key corrections and sections not yet included
- [Credits and licences](docs/credits-and-licences.md)

## Repository layout

```
index.html              the finished game (self-contained)
assets/rufus/           Rufus's expressions and paw as small WebP cut-outs
assets/music/           the looping music track
voice/                  recorded voice clips go here (see voice/README.md)
content/                the full voice script with a file name for every line
art-source/meshy/       original Meshy artwork, master image and expressions
tools/                  Python scripts used to check and prepare the artwork
docs/                   documentation
```

## Status

Working prototype. Not yet trialled with a class or tested on a physical iPad. See [Art pipeline](docs/art-pipeline.md#status) for the expressions still to be made.
