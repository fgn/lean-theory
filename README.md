# Theory Builder

Theory Builder works best on code with repeated structure. It uses Lean to prove when whole steps can collapse into a shortcut, then tests that shortcut in your code.

Give your agent this prompt. Replace **X** with what you want to speed up.

```text
Clone https://github.com/fgn/lean-theory and read skills/theory-builder/SKILL.md.
Follow its links to the companion skills. Use Theory Builder to build a theory
of X in my project. Prove in Lean which work we can skip, then optimize the code.
Check that the results still match and benchmark before and after.
```

[See the Jaro optimization and RapidFuzz comparison](experiments/jaro/cursors/README.md) · [Explore the substring example](experiments/substring/README.md)

![A swallow and a frog studying the same geometric construction](publication/site/assets/bird-and-frog.png)

The bird and frog are fictional problem-solving roles. They do not impersonate real people. References imply no affiliation or endorsement.

[Skills](skills/README.md) · [Research](REPORT.md) · [MIT license](LICENSE)
