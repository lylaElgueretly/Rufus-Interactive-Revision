# Customising

Everything lives in `index.html`. Open it in any text editor (Visual Studio Code is free and works well). The questions, Rufus's lines and the settings are near the top of the main script. The pictures and music are separate files in `assets/`.

**After any change,** run `python tools/build_page.py` to refresh `rufus-offline.html`, the single-file copy for offline use.

## Changing or adding questions

Questions are written with short helper functions, one per question type. The two lists are `STORY` and `REPORT`.

| Helper | Question type |
|---|---|
| `el(quote, answer, [3 wrong], clue, why)` | Build-up elements. Answers are letters `a` to `l` from the `EL` list |
| `sense(quote, answer, [3 wrong], clue, why)` | Sensory details |
| `shift(quote, answer, clue, why, [also accepted])` | Types of shift: Place, Time, Focus, Tone |
| `verb(sentence, answer, [3 wrong], clue, why)` | Movement verbs. Use `___` for the gap |
| `conj(section, sentence, answer, [3 wrong], clue, why, hint)` | Conjunctions and report phrases. `hint` is optional |
| `rep(quote, [accepted answers], clue, why)` | Report elements (all eight shown) |
| `tech(word, true or false, why)` | Technical or not technical |
| `formal(formal phrase, informal phrase, why)` | Formal vocabulary |

**What each field does**

- **clue**: words in the quotation that are highlighted after a first wrong answer. They must match the quotation exactly, including capitals.
- **why**: the plain-language reason shown and read aloud after the answer.
- **hint**: the guiding question for a first wrong answer. Each helper has a default hint for its skill; `conj` accepts your own.

**Example: adding a movement-verb question**

```js
verb("The puppy ___ across the wet floor and crashed into the door.","skidded",["crept","trudged","waded"],"wet floor","Skidded means slid out of control on a slippery surface."),
```

Answers are shuffled for each student, except for report elements, which always show the eight elements in the same order.

> **Keep voice clips matched:** each recorded clip is named after the question's position (`story-01-why.mp3`, `report-12-why.mp3`). Add new questions at the end of a list so existing clip names stay correct, then record the new lines.

## Changing what Rufus says

Near the questions you will find:

- `LINES`: the introduction, silent-mode introduction, hint openers, end-of-round line and the "Hey! Don't stop the music!" line.
- `CHEERS` and `FIXED`: the short titles shown after right answers.

## Recording Rufus's voice

The full script, with a file name for every line, is in `content/rufus_voice_script.csv` (116 lines, about 7,700 characters).

The quickest way to make every clip at once is a batch text-to-speech service that accepts a spreadsheet and names each file from a column. `content/rufus_voice_for_ttsai.csv` is formatted for the TTS.ai batch tool (a `text` column and a `filename` column). Choose one British male voice, generate MP3s, download the ZIP and unzip it into the `voice/` folder.

- Unregistered use of that service may cap each upload; a free account removes the cap for a script this size.
- Choose a voice with the qualities you want (warm, crisp, educated British). Do not imitate a real actor's voice.
- Any line without a clip falls back to the device's own voice, so you can record gradually.

## Changing the music

1. Replace `assets/music/rufus-music-loop.mp3` with your track, keeping the same file name. An instrumental track that loops cleanly works best.
2. Run `python tools/build_page.py` to refresh the offline copy.
3. Set Rufus's dance speed to the track's tempo: change `BPM=90` in `index.html` to the track's beats per minute.

## Changing Rufus's artwork

1. Put the new Meshy images in `art-source/meshy/` (see [Art pipeline](art-pipeline.md)).
2. Check each one lines up with the master: `python tools/check_alignment.py art-source/meshy/02_base_v2_MASTER.png art-source/meshy/NEW.png`
3. Update the `SOURCES` table in `tools/make_web_assets.py` if needed, then run it to make the cut-outs.
4. Run `python tools/build_page.py` to refresh the offline copy.

To connect a new expression to a moment, edit the `EYEIMG` table in `index.html`. For example, when the kind-eyes picture (`kind.webp`) exists, add it to the `IMG` list in `index.html` (`kind:"assets/rufus/kind.webp"`), change `kind:"open"` to `kind:"kind"` in `EYEIMG`, and rebuild the offline copy.

## Python set-up for the tools

```
pip install pillow numpy opencv-python-headless
```
