# Configuring Coding Hints in Neovim

Neovim has a built-in LSP (Language Server Protocol)
client that can communicate with language servers to provide coding hints,
such as autocompletion, go-to-definition, and more.

I have also included the
[nvim-lint plugin](https://github.com/mfussenegger/nvim-lint) for linting,
which also provides coding hints, but does not provide editing features like
refactoring, go-to-definition, and more.

On top of that, I have included the
[conform.nvim plugin](https://github.com/stevearc/conform.nvim) for formatting,
which restructures your code to make it more readable and consistent.

To configure coding hints in Neovim, you need to follow these steps:
1. Install a tool for the programming language you want to use.
2. Configure Neovim to use the tool.

## 1. Installing a Tool

There are a few different ways to install a tool,
depending on the language and the tool you want to use.
Your choice of tool may depend on the features you want,
performance, ease of installation, and more. Notably, many, but not all,
language servers have configurations given by
[the nvim-lspconfig plugin](https://github.com/neovim/nvim-lspconfig),
so you don't have to worry about configuring the language server itself.

### Installing Tools with Mason

[Mason](https://github.com/mason-org/mason.nvim) is a Neovim plugin
that provides a central interface for managing external tools.
The tools are installed for Neovim only,
and they are not available in the terminal.
Because  many of them still require some
other package manager to be installed,
I have not included Mason in the default configuration.

### Installing Tools with a Package Manager

Most tools can be installed with some package manager.
Each tool may need to be installed with a different package manager.
Here are a few examples of package managers you may need to use:
- npm (Node.js)
- pip / uv (Python)
- gem (Ruby)
- cargo (Rust)
- go (Go)
- apt / dnf / pacman / nix (Linux)
- winget / choco / scoop (Windows)

## 2. Configuring Neovim to Use the Tool

Once you have installed the tool, you need to configure Neovim to use it.

Language servers are configured with the built-in LSP client.
There are some configurations I've included in `lua/djnlspconfig.lua`.

Linters are configured with the nvim-lint plugin.
They are configured in `lua/plugins/coding/nvim-lint.lua`.

Formatters are configured with the conform.nvim plugin.
They are configured in `lua/plugins/coding/conform-nvim.lua`.

If you need help configuring a specific tool, you can refer to the documentation of the tool,
as well as the help pages and github repositories of the plugins I mentioned above
(including the nvim-lspconfig plugin for language servers).
