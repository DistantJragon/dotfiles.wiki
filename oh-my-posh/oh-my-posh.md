# oh my posh Introduction

[oh my posh](https://ohmyposh.dev/) is a prompt theme engine for various shells.

# I've Stopped Using oh my posh (Again)

I've tried using oh my posh a couple times now.
While I've thought it looks very nice,
each time I try using a right prompt,
which causes an issue where the right prompt leaks onto different lines
when the terminal is resized.
This isn't an issue specific to oh my posh,
as evident from simply setting RPROMPT in zsh can trigger the same issue.

To remedy this, I've come up with the idea of
just having a constant width prompt of 80 characters.
This way, the "right prompt" will almost never leak onto different lines,
unless the terminal is resized to be smaller than 80 characters,
which is a bit extreme for a terminal width anyway.
Unfortunately, this is not a feature that oh my posh supports,
at least from what I've read,
so I just implemented my own custom prompt in zsh.
