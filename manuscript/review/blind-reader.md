# Pass B: the blind reader

The second of the two reviews every chapter gets before the author reads it (`PROCEDURE.md`, Stage 4). Author's design, 14 December 2026.

## The packet

Only two files, both reader editions (`python3 tools/outline.py render --edition reader --section <slug>`, cut to the chapter):

1. the previous locked chapter (for a section's first chapter, the last chapter of the section before);
2. the new chapter.

Nothing else: no `brief.md`, no canon, no scene records, no research, no drafting notes, no earlier reviews. The reviewer is a reader who knows only what those pages have told them.

## The prompt

> You are a first-time reader of a historical novel. Read only these two files: `<previous chapter>`, which you have already read, and `<new chapter>`, which you are reviewing. Do not open anything else.
>
> Report, in five sections, every instance of:
>
> 1. **Cold-drop names.** A person or place named without the text saying who or what they are, or what they are to the point-of-view character. A name the previous chapter explained is fine.
> 2. **POV knowledge leaks.** Any name, fact or trait the point-of-view character uses before he has seen it or heard it on the page.
> 3. **POV anchor and pronouns.** Whose point of view each scene is in must be unmistakable in its first paragraph. Flag any "he", "him" or "his" that could point to two people.
> 4. **Geography and motive gaps.** Any unbridged leap in place, time, job, travel route or reason: where a reader would ask "how did he get here?" or "why is he doing this?"
> 5. **Local echoes and clunky dialogue.** A detail or phrase repeated within a page or two, a repeated formula across the chapter, and any line of dialogue nobody would say aloud.
>
> For each finding: the scene (by its first words), a verbatim quote, the problem in one sentence, and a proposed fix. If you searched a category and found nothing, say so. Under 800 words. End with the three places where you, as a reader, were most confused or least convinced.
