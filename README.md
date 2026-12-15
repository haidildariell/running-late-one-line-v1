# Running Late One Line

Entry for the make.fun bounty "One Line: The Funniest Reason You Are Running Late Today".

Bounty: https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![make.fun rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/haidildariell/running-late-one-line-v1/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![make.fun reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/haidildariell/running-late-one-line-v1/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

## What it does

`main.py` (Python standard library only) writes one short late excuse
to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, falling
back to `/output`). The line is assembled from three beats: a neighbor's
parrot learns the doorbell, rings it eleven times, and the narrator
answers in a towel to a bird demanding rent.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT. See `LICENSE`.
