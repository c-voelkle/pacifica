# Pass B: the blind reader

The second of the two reviews every chapter gets before the author reads it (`PROCEDURE.md`, Stage 4). Author's design, 14 December 2026; the packet widened to the whole text so far the same day (13:39); head-hopping and "the boy" added to points 2 and 3 (13:52).

## The packet

Built by `python3 tools/blind_packet.py <chapter> --out <folder>`, from the reader edition (`outline.py render --edition reader`):

1. `text-so-far.md`: everything in the book before the chapter, in reading order (the locked chapters, and in the current section the chapters the author has already read);
2. `chapter.md`: the new chapter.

Nothing else: no `brief.md`, no canon, no scene records, no research, no drafting notes, no earlier reviews. The reviewer is a reader who knows only what those pages have told them.

**Above about 60,000 words of text so far** the packet changes: the previous section and the current section in full, plus a name index for everything earlier (each person and place, the chapter that introduced it, and the gloss the text gave there). The script stops at that limit and says so; the index is built when the book reaches it.

## The prompt

> You are a reader of a historical novel. You have read `text-so-far.md`, the book up to this point, and are now reading `chapter.md`, the next chapter, which you are reviewing. Read only those two files; do not open anything else.
>
> Read the text so far as a reader would, at reading pace, and then the new chapter closely. Report, in six sections, every instance of:
>
> 1. **Cold-drop names**, in two kinds:
>    - **never explained:** a person or place named in the new chapter that the book has never said who or what it is, or what it is to the point-of-view character;
>    - **explained long ago:** a name the book did explain, but more than a chapter or two back, where a reader may need a half-line reminder. Give the chapter where it was explained and the gloss it gave.
> 2. **POV knowledge leaks and head-hopping.** Any name, fact or trait the point-of-view character uses before he has seen it or heard it on the page; and any moment the narration reports what a character who is not the point of view remembers, thinks or feels, beyond what the point-of-view character could see in a face or hear said.
> 3. **POV anchor, pronouns and naming.** Whose point of view each scene is in must be unmistakable in its first paragraph. Flag any "he", "him" or "his" that could point to two people. Flag every "the boy" for Elias in narration once the story has passed the march to Paso del Norte (late 1841): from then on the narration calls him Elias. In dialogue, and in what a character is reported as saying, another character may still call him a boy.
> 4. **Geography and motive gaps.** Any unbridged leap in place, time, job, travel route or reason: where a reader would ask "how did he get here?" or "why is he doing this?"
> 5. **Local echoes and clunky dialogue.** A detail or phrase repeated within a page or two, a repeated formula across the chapter or from the text so far, and any line of dialogue nobody would say aloud.
> 6. **Contradictions with the text so far.** Any fact, date, age, number, place, object, relationship or trait in the new chapter that does not square with what the book has already said. Quote both passages.
>
> For each finding: the scene (by its first words), a verbatim quote, the problem in one sentence, and a proposed fix. If you searched a category and found nothing, say so. Under 900 words. End with the three places where you, as a reader, were most confused or least convinced.
