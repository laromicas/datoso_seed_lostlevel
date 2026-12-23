"""The 2.0 definition of the seed (datoso 2 uses it from phase 8 of the overhaul; until then the 1.x modules)."""
from dataclasses import replace

from datoso.seed import DatInfo, FetchContext, NameContext, NameParts, SeedDefinition, Source, split_name

from datoso_seed_lostlevel import __description__, __version__

URL = 'https://github.com/televandalist/lost-level-archive/archive/refs/heads/main.zip'
FOLDERS = ('DATs', 'Legacy DATs', 'Extra', 'Header Files')  # of the repository


def name(dat: DatInfo, _ctx: NameContext) -> NameParts:
    """Name a DAT by its description: ``[<company> - ]<system>``; the archive has its own folder in each system."""
    company, *system = split_name(dat.full_name or '')
    if not system:
        company, system = None, [company]
    return NameParts(company=company, system=' - '.join(system), collection='Lost Level',
                     date=dat.header.get('version', '').removeprefix('v').strip() or None)


def name_extra(dat: DatInfo, ctx: NameContext) -> NameParts:
    """Name an Extras DAT: ``<company> - <system> (Extras)`` or ``… - Extras``."""
    parts = name(dat, ctx)
    system = (parts.system or '').replace(' (Extras)', '').replace(' - Extras', '')
    return replace(parts, system=system, suffixes=('Extras',))


def fetch(ctx: FetchContext) -> None:
    """Download the repository and keep its DAT folders."""
    ctx.extract(ctx.download(URL), members=lambda file: file.split('/')[0] in FOLDERS, strip='lost-level-archive-main')


LOST_LEVEL = {'key': 'url', 'operator': 'contains', 'value': 'lost-level-archive'}
EXTRAS = 'Extra/Lost Level Archive Extras'

SEED = SeedDefinition(
    name='lostlevel', prefix='lostlevel', description=__description__, version=__version__,
    fetch=fetch,
    sources=(Source(folder='DATs', namer=name), Source(folder=EXTRAS, namer=name_extra)),
    rules=(
        {'name': 'Lost Level Extras', 'priority': 60, 'source': EXTRAS,
         'rules': [LOST_LEVEL, {'key': 'name', 'operator': 'contains', 'value': 'Extras'}]},
        {'name': 'Lost Level', 'source': 'DATs', 'rules': [LOST_LEVEL]},
    ),
)
