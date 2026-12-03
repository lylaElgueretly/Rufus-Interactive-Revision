# How it works

## The student journey

1. **Loading.** Paw prints fill in across the screen while the page loads, then the student picks **Story revision** or **Report revision**. That tap also lets the browser start the sound. Silent mode can be switched on from this screen.
2. **Introduction.** Rufus presses the sound button with his paw, the music starts and he explains the one rule: *"Get it right and we keep dancing. Get it wrong and I'll stop the music to help."*
3. **Questions.** One question at a time, with multiple-choice answers. The question card shows the section, the question number and any quotation from the text.
4. **End screen.** The number right first time, the number to practise, and buttons to practise mistakes, try the other sheet or start again.

## What happens after each answer

| Situation | Music | Rufus | Bubble | Voice |
|---|---|---|---|---|
| Right first time | Keeps playing | Keeps dancing | Short note on why the answer is right | Silent (can be replayed with "Hear it again") |
| First wrong answer | Rufus presses the button and stops it | Sassy squint, then kind eyes | "Not quite!", a hint, and the clue highlighted in the quotation | Reads the hint |
| Right after a mistake | Rufus presses the button and restarts it | Back to dancing | "You fixed it!" with the reason | Silent |
| Second wrong answer | Stays off | Kind eyes | "Here's the answer" with the reason; the right answer turns teal | Reads the explanation |

If a student taps the sound button themselves, Rufus objects ("Hey! Don't stop the music!") and turns it back on.

## Controls

The top bar shows the section, progress, and four buttons:

- **Music**: turns the music on or off.
- **Voice**: turns Rufus's voice on or off.
- **Silent**: turns all sound off in one tap.
- **Menu**: returns to the start screen.

## Rufus's expressions

| Moment | Expression |
|---|---|
| Music playing | Eyes closed, enjoying the music, head bobbing in time |
| Reading the question | Eyes glancing at the question card |
| Wrong answer | Sassy narrowed squint and smirk |
| Explaining | Kind, encouraging eyes |
| Talking | Mouth moves with a talking-mouth overlay |
| End of a round | Big happy grin |

## Voice

Rufus speaks from recorded clips in the `voice/` folder when they exist. For any missing clip, the page uses the device's own voice, choosing the closest available British male voice (for example Microsoft Ryan in Edge, Google UK English Male in Chrome, or Arthur or Daniel on an iPad). Device voices differ from tablet to tablet; recorded clips sound the same everywhere. Music is lowered while Rufus speaks, except on iPads and iPhones, where Apple does not let web pages change volume.

## Layout

The page fits one screen with no scrolling on laptops and tablets. In landscape, Rufus and his speech bubble sit on the left and the question card on the right, with the bubble and card aligned at the top. In portrait, Rufus and his bubble sit side by side above the question card. On phones, the longest questions may need a short scroll inside the card.
