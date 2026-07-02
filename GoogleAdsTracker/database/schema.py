from sqlalchemy import Column, DateTime, Integer, MetaData, String, Table, Text, insert, select


metadata = MetaData()

imports = Table(
    "imports",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("file_name", String),
    Column("import_date", DateTime),
    Column("visit_domain", String),
    Column("cu_profile", String),
    Column("total_rows", Integer),
    Column("raw_data", Text),
)

raw_data = Table(
    "raw_data",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("import_id", Integer),
)

placement_status = Table(
    "placement_status",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("placement", String),
    Column("status", String),
)

header_library = Table(
    "header_library",
    metadata,
    Column("id", Integer, primary_key=True, autoincrement=True),
    Column("header_name", String, unique=True),
    Column("display_name", String),
)

settings = Table(
    "settings",
    metadata,
    Column("setting_key", String, primary_key=True),
    Column("setting_value", String),
)

DEFAULT_HEADERS = [
    "browser",
    "isp",
    "country",
    "landing_page",
    "offer",
    "mobile",
    "os",
    "block_reason",
    "visit_domain",
]

DEFAULT_SETTINGS = {
    "TargetCPA": "15",
    "EvaluationClicks": "100",
    "Currency": "USD",
    "Theme": "Dark",
    "DefaultDataScope": "All",
}


def seed_default_data(engine) -> None:
    with engine.begin() as connection:
        for header_name in DEFAULT_HEADERS:
            exists = connection.execute(
                select(header_library.c.id).where(
                    header_library.c.header_name == header_name
                )
            ).first()
            if exists is None:
                connection.execute(
                    insert(header_library).values(
                        header_name=header_name,
                        display_name=header_name,
                    )
                )

        for key, value in DEFAULT_SETTINGS.items():
            exists = connection.execute(
                select(settings.c.setting_key).where(settings.c.setting_key == key)
            ).first()
            if exists is None:
                connection.execute(
                    insert(settings).values(
                        setting_key=key,
                        setting_value=value,
                    )
                )
