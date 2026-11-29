![Datoso](https://github.com/laromicas/datoso/blob/master/bearlogo.png?raw=true)

# Datoso Seed Lost Level Archive

[Datoso](https://github.com/laromicas/datoso) is a Python command line tool that downloads DAT files and organizes
them into a [ROMVault](https://www.romvault.com/)-compatible DatRoot.
This seed adds the [Lost Level Archive](https://github.com/televandalist/lost-level-archive) DATs.

## What it fetches

Lost Level Archive gives a home to verified dumps that have no No-Intro or Redump DAT: homebrew, bootlegs, hacks,
translations, undubs, betas, demos, prototypes and odd extractions, mostly from RetroAchievements' hash database.

The seed downloads the repository and processes:

- `DATs`: the main DATs, one per system.
- `Extra/Lost Level Archive Extras`: the extras DATs.

`Legacy DATs` and `Header Files` are downloaded too, but not processed.

## Installation

Requires Python 3.11+. Use pip (a virtual environment is recommended):

```bash
pip install datoso-seed-lostlevel
pip install "datoso[lostlevel]"   # same, through datoso's extras (also in "datoso[all]")
```

## Usage

```bash
datoso lostlevel --fetch --process   # or -f -p
datoso lostlevel -h                  # every option
```

See [Datoso](https://github.com/laromicas/datoso) for configuration and the other commands.

## TODO

- Tests

## Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
Please make sure to update tests as appropriate.

## License

[MIT](https://choosealicense.com/licenses/mit/)
