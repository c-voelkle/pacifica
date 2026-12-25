# Pass B: the two blind readers

Two of the three reviews every chapter gets before the author reads it (`PROCEDURE.md`, Stage 4). Author's design of 14 December 2026, rebuilt on 22 December 2026 in two passes (B1 and B2), after the book passed 60,000 words and gained a second Core POV. Each reader works in its own fresh context and reads only its packet.

## What goes into a packet

Only reader-edition prose, and the **reader memory** in `manuscript/review/memory/`:

- `digest/<section folder>.md`: a summary of each locked section, chapter by chapter, of what happened on the page;
- `ledger.md`: what the pages have said about people, places and institutions, objects and promises, and who knows what.

Both are written from the locked reader edition only and read once by the author (Stage 6). No brief, canon, scene record, research, note or earlier review ever goes into a packet. The scene records of the chapter under review choose B1's recalled scenes inside the script and are never written out.

## B1: continuity and craft

Built by `python3 tools/blind_packet.py <chapter> --mode continuity --out <folder>` (an interchapter by its number, `I-3`):

1. `memory.md`: the summaries of every section before the recent text, then the ledger;
2. `recent.md`: the previous section, any interchapter after it, and the current section up to the chapter, in full;
3. `recalled.md`: up to four earlier scenes, verbatim: the scenes that planted the threads this chapter pays off, then the scenes that share its rarer people (`--explain` tells the drafter why each was chosen; the reviewer is not told);
4. `chapter.md`: the new chapter.

About 25,000 words; the script warns above 32,000.

> You are a careful reader of a historical novel. You have the book's earlier sections as summaries and a ledger of what its pages have established (`memory.md`), its recent chapters in full (`recent.md`), some earlier scenes as printed (`recalled.md`), and the next chapter (`chapter.md`), which you are reviewing. Read only those four files; do not open anything else.
>
> Read `memory.md` and `recent.md` as a reader would, and `recalled.md` as a reference, then the new chapter closely. Report, in six sections, every instance of:
>
> 1. **Cold-drop names never explained:** a person or place in the new chapter that nothing in your files has said who or what it is, or what it is to the point-of-view character.
> 2. **POV knowledge leaks and head-hopping.** Any name, fact or trait the point-of-view character uses before the pages have shown that character seeing or hearing it; check the ledger's table of who knows what, and say which row the leak breaks. And any moment the narration reports what a character who is not the point of view remembers, thinks or feels, beyond what the point-of-view character could see in a face or hear said.
> 3. **POV anchor and pronouns.** Whose point of view each scene is in must be unmistakable in its first paragraph. Flag any "he", "him", "his", "she" or "her" that could point to two people.
> 4. **Geography and motive gaps.** Any unbridged leap in place, time, job, travel route or reason, where a reader would ask how the point-of-view character got here or why they are doing this.
> 5. **Local echoes and clunky dialogue.** A detail or phrase repeated within a page or two, a formula repeated across the chapter or from the recent chapters, and any line of dialogue nobody would say aloud.
> 6. **Contradictions with anything earlier.** Any fact, date, age, number, place, object, relationship or trait in the new chapter that does not square with your files. Quote both passages, and say which file the earlier one is in; a contradiction with a summary alone is a query, not a finding, because a summary can be wrong.
>
> For each finding: the scene (by its first words), a verbatim quote, the problem in one sentence, and a proposed fix. If you searched a category and found nothing, say so. Under 1,000 words.

## B2: the natural-memory reader

Built by `python3 tools/blind_packet.py <chapter> --mode reader --out <folder>`:

1. `memory.md`: the summaries of every earlier section (a section the window cuts is summarised whole); no ledger;
2. `recent.md`: the last four chapters before this one, with any interchapter among them or just before the first;
3. `chapter.md`: the new chapter.

About 15,000 words; the script warns above 20,000. This reader has no ledger and no recalled scenes on purpose: it should forget what a reader forgets.

> You are reading a historical novel for pleasure, and the publisher has asked for your honest reaction to its next chapter. `memory.md` is what you remember of the book's earlier parts; `recent.md` is what you read in the last few evenings; `chapter.md` is tonight's chapter. Read only those three files; do not open anything else, and do not go back to look things up: if you cannot remember something, that is a finding.
>
> Read the recent chapters at reading pace, then the new chapter closely. Report, in six sections:
>
> 1. **Names you had to reach for:** anyone or anything in the new chapter that the book explained long ago but that you could not place without a half-line reminder. Say what you half remembered.
> 2. **Leaps:** any jump in place, time or reason that left you asking how the point-of-view character got here or why they did this.
> 3. **What went unsaid:** for each scene, in one sentence, the tension, secret or feeling you sensed beneath what was said or shown. Then flag any moment that told you outright what you would rather have inferred, and any scene where you sensed nothing at all.
> 4. **Whose head you were in:** for each scene, whether you knew whose point of view it was within three sentences, without the dateline, and how. If there is more than one point-of-view character, say whether they sound unlike each other, with a quoted line that proves it or a pair that does not.
> 5. **Fresh or familiar:** any scene whose staging, argument, or ending cadence felt like a repeat of an earlier chapter's. Quote both, or the earlier one as you remember it.
> 6. **Where it landed and where it went dead:** the moment that moved you most, the place you stopped caring, and anywhere you were confused or unconvinced.
>
> For each finding: the scene (by its first words), a verbatim quote, the reaction in one sentence, and, where you have one, a fix. If a section has nothing, say so. Under 1,200 words.

## The section read (Stage 5)

Built by `python3 tools/blind_packet.py --section <slug> --out <folder>`: `memory.md` (the summaries of everything before the section) and `section.md` (the section in full). The B2 prompt, with `section.md` in place of `recent.md` and `chapter.md`, and three questions added:

> 7. **The pacing curve:** chapter by chapter, where the section quickened and where it dragged.
> 8. **The voices across the section:** whether each point-of-view character kept a voice of their own from first chapter to last.
> 9. **The ending:** what you expect to happen next, and what you most want to know.

## What the drafter does with the answers

- Every finding is checked against the text before anything is changed; a reader's misreading is a finding about the prose only if the prose allows it.
- B2's third answer is laid beside each scene's `unsaid` line: **landed** (the reader sensed it without being told), **leaked** (the reader was told, or names it outright), or **vanished** (the reader sensed nothing). A leak is cut; a vanished line gets one more concrete particular, never an explanation.
- The three reviews (Pass A, B1, B2) go into one fix list, applied before the author reads.
