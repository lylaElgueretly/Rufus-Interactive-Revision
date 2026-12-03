"""Move Rufus's crescent pupils without changing his eye style.

Meshy tends to replace the glossy grey eyes and crescent pupils with plain
cartoon pupils whenever it edits open eyes. This script takes the master image
and moves its own pupils instead, so the style stays consistent.

Usage:
    python tools/shift_pupils.py MASTER.png DX DY OUTPUT.png

    DX: pixels to move sideways (negative is towards the viewer's left)
    DY: pixels to move up or down (negative is up)

Examples used in this project:
    looking at the question:  -13  2
    thinking (up and right):   10 -12

The eye boxes below match the master image at 1024 x 1024. If a new master is
made, check and update them.
"""
import sys

import cv2
import numpy as np

EYE_BOXES = [(330, 395, 415, 465), (605, 395, 690, 465)]  # x0, y0, x1, y1


def main(src, dx, dy, out):
    im = cv2.imread(src)
    res = im.copy()
    for x0, y0, x1, y1 in EYE_BOXES:
        roi = im[y0:y1, x0:x1]
        gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
        mask = (gray < 120).astype(np.uint8) * 255
        n, lab, stats, _ = cv2.connectedComponentsWithStats(mask)
        keep = np.zeros_like(mask)
        if n > 1:
            keep[lab == 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])] = 255
        soft = cv2.GaussianBlur(cv2.dilate(keep, np.ones((3, 3), np.uint8)), (3, 3), 0)
        hole = np.zeros(im.shape[:2], np.uint8)
        hole[y0:y1, x0:x1] = cv2.dilate(keep, np.ones((5, 5), np.uint8), iterations=2)
        res = cv2.inpaint(res, hole, 7, cv2.INPAINT_TELEA)
        a = (soft.astype(float) / 255)[..., None]
        tx, ty = x0 + dx, y0 + dy
        target = res[ty:ty + (y1 - y0), tx:tx + (x1 - x0)].astype(float)
        res[ty:ty + (y1 - y0), tx:tx + (x1 - x0)] = (roi * a + target * (1 - a)).astype(np.uint8)
    cv2.imwrite(out, res)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4])
