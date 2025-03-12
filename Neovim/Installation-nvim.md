# General Installation

See the [installation page on the Neovim wiki](https://github.com/neovim/neovim/blob/master/INSTALL.md) to see options
for installing Neovim on your system, although I would recommend using a package manager as discussed below.
Installing my config can be done using [GNU Stow](https://www.gnu.org/software/stow/) on Linux,
and using the `install.ps1` script included in the "install" directory on Windows.

> [!WARNING]
> Please read any script you download from the internet before running it.

# Recommended Tools

- A package manager (e.g. `apt`, `brew`, `pacman`, `winget`, `choco`, etc.)  
  While installing Neovim without a package manager is possible, updating the Neovim program is much easier with one.
  From my observations, the chocolatey package manager for Windows is the most popular package manager, however, some
  are concerned about the security of chocolatey due to most packages running third-party scripts during installation.

- [A Nerd Font](https://www.nerdfonts.com/)  
  This is a font that includes a lot of icons and symbols that Neovim can use.
  It is not required, but it is recommended,
  as some symbols will show as generic Unicode placeholders instead of symbols.
  Your terminal emulator must also be configured to use this font.

> [!WARNING]
> Windows Terminal can have trouble selecting a Nerd Font on launch if the font is installed for only the
> current user.
> To fix this, uninstall the font and reinstall it for all users.
>
> Also, selecting a font with Mono at the very end of the name will
> [allegedly](https://nvchad.com/docs/quickstart/install) cause icons to render smaller.
>
> "JetbrainsMono Nerd Font and not JetbrainsMono Nerd Font **Mono**"

- Other tools required for various Neovim plugins and functionalities  
  There are many plugins and tools that can be used with Neovim, and some of them require additional tools to be useful.
  pip with Python, and npm with Node.js are common requirements for plugins used in these dotfiles, however,
  they don't satisfy all requirements.
  I would recommend looking at the plugins,
  especially all the packages and LSPs I've included in the lists that are given to Mason,
  and removing the ones you don't need.
  Then, you can install the required tools for the remaining plugins.

> [!TIP]
> After cloning the repository, you can rename `init.lua` to prevent it from being loaded,
> so you can look through the configuration files with nvim and remove the plugins you don't need.
> You can also run nvim with `nvim -u NORC` to prevent `init.lua` from being loaded.
>
> Most Mason packages that will be installed can be found in `lua/plugins/config/mason/packages.lua`.
> LSPs can be found in `lua/plugins/config/lsp/mason-lspconfig/lsps.lua`.
> You can comment out the packages you don't need in those files.
> You can also add more to the files (especially LSPs).
> More information on how the config files work can be found later in the wiki.

# Other Tools

- [ripgrep](https://github.com/BurntSushi/ripgrep)  
  This is a fast search tool that [Telescope](https://github.com/nvim-telescope/telescope.nvim), a Neovim plugin,
  can use to search for text in files.
  It is not required, but it is recommended, because it enables useful functions (`live_grep` and `grep_string`).
  It can be installed with most package managers.

- A C compiler  
  A few features and plugins require a C compiler to be installed and available in the PATH.
  Here are a few examples:

  1. [nvim-treesitter](https://github.com/nvim-treesitter/nvim-treesitter) (for some languages)
  2. [vim-matchup](https://github.com/andymass/vim-matchup)

- [cmake](https://cmake.org/)  
  [telescope-fzf-native](https://github.com/nvim-telescope/telescope-fzf-native.nvim) is built with cmake, and it allows
  [Telescope](https://github.com/nvim-telescope/telescope.nvim) to fuzzy find files with fzf.
  It also accelerates searching.
  (telescope-fzf-native will use [make](https://www.gnu.org/software/make/) if it is installed and cmake is not.)

- [ctags](https://github.com/universal-ctags/ctags)  
  [vim-gutentags](https://github.com/ludovicchabant/vim-gutentags) automatically generates ctags
  (although I only ever planned to use gutentags so VimTeX could enable jumping between tags,
  and as of writing, it seems I have disabled automatic ctags generation, including by accident TeX files).
