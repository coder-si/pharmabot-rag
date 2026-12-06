# The presentation

| File | What |
|---|---|
| `PharmaBot_Presentation.pdf` | **7 slides**, 16:9. This is what you project. |
| `PharmaBot_Presenter_Notes.pdf` | **2 pages**, A4, light background. Print it, hold it. Not for the screen. |

## First thing to do

Open `build_deck.py` and edit the `TEAM` block at the top - team name, college,
and your five names. Then:

```bash
python presentation/build_deck.py
```

Both PDFs rebuild in about five seconds. Names appear on the title slide and in
the footer of each presenter's slide.

## One slide each

| Slide | What | Who |
|---|---|---|
| 1 | Title and headline numbers | opener |
| 2 | The problem, and what we built | Presenter 1 |
| 3 | **The data: where it came from** | Presenter 2 |
| 4 | How it works: the pipeline | Presenter 3 |
| 5 | Safety: knowing when not to answer | Presenter 4 |
| 6 | Results | Presenter 5 |
| 7 | Honest limitations, and the close | Presenter 5 |

About eight minutes with a live demo between slides 2 and 3, or after slide 7 if
the judges prefer to see it at the end.

## The notes are the half that is easy to skip

Page 1 is what each presenter should actually *say* - not a repeat of the slide,
but the framing, the one line worth memorising, and what to volunteer before
being asked. Page 2 is twelve questions judges really ask, with short answers,
plus what to do if the demo misbehaves.

The three answers worth knowing cold: **where the data came from**, **the
semaglutide story**, and **why the default path has no generative step**.

## Every number comes from the project

The deck reads `eval/results/summary.json`, `eval/results/ablation.json` and
`data/dataset_report.txt` at build time. Re-run the evaluation and rebuild, and
the slides update themselves. Nothing is typed by hand, so the deck cannot
quietly disagree with the system it describes.

`deck.html` and `notes.html` are the sources if you need to lift a slide - but
present from the PDFs. No font substitution, no layout shift between machines.
