# Even-Square Sum

Entry for make.fun's *First-to-Pass Even-Square Sum* bounty
(`u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c`).

`main.py` reads every case the grader mounts at `/input/<id>.in` — one line of
space-separated decimal integers — and writes the sum of the squares of the even
integers to `/output/<id>.out`. Python's exact integers handle values of up to
1,000 digits; 500,000 tokens parse in under half a second.

Run it locally against the kit's examples with:

```sh
node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver process
```
