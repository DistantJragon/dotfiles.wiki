# Neovim Introduction

[Neovim](https://neovim.io/) (AKA nvim) is a highly modular and customizable text editor. It is a fork of Vim, which
itself is an offshoot of Vi (Vi IMproved). Neovim is a great option as a powerful text editor for developers that can be
extended to be a full-fledged IDE. Its UI is text-based, so it can be run solely in a terminal, making it great when
remoting into a machine. It is also cross-platform, so it can be used on Windows, macOS (x86 and ARM), and Linux.

# How I Use Neovim

I use Neovim as my primary text editor for all programming and text editing tasks. I have attempted to make my Neovim
configuration turn Neovim into an IDE-like experience. This configuration adds features like code snippets with LuaSnip,
code linting with nvim-lint, tab completion with nvim-cmp, and more.

# Recommended Installation

- A package manager (e.g. `apt`, `brew`, `pacman`, `winget`, `choco`, etc.)
  While installing Neovim without a package manager is possible, updating the Neovim program is much easier with one.
  From my observations, the chocolatey package manager for Windows is this most popular package manager, however, some
  are concerned about the security of chocolatey due to most packages running third-party scripts during installation.

- [ripgrep](https://github.com/BurntSushi/ripgrep)
  This is a fast search tool that Telescope, a Neovim plugin, can use to search for text in files. It is not required,
  but it is recommended, because it enables useful functions (`live_grep` and `grep_string`). It can be installed with
  most package managers.

- [A Nerd Font](https://www.nerdfonts.com/)
  This is a font that includes a lot of icons and symbols that Neovim can use. It is not required, but it is
  recommended, as some symbols will show as generic Unicode placeholders instead of symbols. Your terminal emulator must
  also be configured to use this font.

  > [!WARNING]
  > Windows Terminal can have trouble selecting a Nerd Font on launch if the font is installed for only the
  > current user. To fix this, uninstall the font and reinstall it for all users.

- Other tools required for various Neovim plugins and functionalities
  There are many plugins and tools that can be used with Neovim, and some of them require additional tools to be
  useful. pip with Python, and npm with Node.js are common requirements for extensions used in these dotfiles, however,
  they don't satisfy all requirements. I would recommend looking at the plugins, especially all the packages and LSPs
  I've included in the install lists that are given to Mason, and removing the ones you don't need.
  Then, you can install the required tools for the remaining plugins.

  > [!TIP]
  > After cloning the repository, you can rename `init.lua` to prevent it from being loaded, so you can look through the
  > configuration files with nvim and remove the plugins you don't need. You can also run nvim with `nvim -u NORC` to
  > prevent `init.lua` from being loaded.

  > [!NOTE]
  > Most Mason packages that will be installed can be found in `lua/plugins/config/mason/packages.lua`. LSPs can be
  > found in `lua/plugins/config/lsp/mason-lspconfig/lsps.lua`. You can comment out the packages you don't need in those
  > files. You can also add more to the files (especially the LSPs). More information on how the config files work can
  > be found later in the wiki.
