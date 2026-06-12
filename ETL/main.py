# IMPORTAR BIBLIOTECAS

import pandas as pd
import glob
import os

# LOCALIZAR ARQUIVOS TXT

arquivos = sorted(
    glob.glob("data/raw/*.txt")
)

print(f"Arquivos encontrados: {len(arquivos)}")

arquivo = arquivos[0]

df = pd.read_csv(
    arquivo,
    header=[0,1]
)

df.columns = [col[1] for col in df.columns]

print(df.columns.tolist())

# LISTA DE DATAFRAMES

dfs = []

# LOOP DE TRATAMENTO

for arquivo in arquivos:

    print(f"Lendo {arquivo}")

    # Ler TXT como CSV
    df = pd.read_csv(
        arquivo,
        header=[0,1]
    )

    # Achatar colunas MultiIndex
    df.columns = [
        col[1]
        for col in df.columns
    ]

    # Ano do draft
    ano = int(
        os.path.basename(arquivo)
        .replace("draft_", "")
        .replace(".txt", "")
    )

    # Adicionar coluna draft_year
    df["draft_year"] = ano

    # Verificar se as colunas existem
    print(df.columns.tolist())

    # Selecionar colunas úteis
    df = df[
        [
            "Pk",
            "Tm",
            "Player",
            "College",
            "Yrs",
            "WS",
            "WS/48",
            "BPM",
            "VORP",
            "draft_year"
        ]
    ]

    # Remover linhas repetidas de cabeçalho
    df = df[
        df["Pk"] != "Pk"
    ]

    # Renomear colunas
    df = df.rename(
        columns={
            "Pk": "pick",
            "Tm": "team",
            "Player": "player",
            "College": "college",
            "Yrs": "years",
            "WS": "win_shares",
            "WS/48": "ws_per_48",
            "BPM": "bpm",
            "VORP": "vorp"
        }
    )

    # Converter tipos
    numeric_cols = [
        "pick",
        "years",
        "win_shares",
        "ws_per_48",
        "bpm",
        "vorp"
    ]

    for col in numeric_cols:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    # Tratar universidades nulas
    df["college"] = df["college"].fillna(
        "International"
    )

    # Criar Draft Tier
    def draft_tier(pick):

        if pd.isna(pick):
            return None

        if pick <= 5:
            return "Top 5"

        elif pick <= 14:
            return "Lottery"

        elif pick <= 30:
            return "First Round"

        return "Second Round"

    # Aplicar Draft Tier
    df["draft_tier"] = df["pick"].apply(
        draft_tier
    )

    # Adicionar DataFrame tratado
    dfs.append(df)

# VERIFICAÇÃO

print(f"\nDataFrames carregados: {len(dfs)}")

for i, df in enumerate(dfs):

    print(
        f"DF {i}:",
        df.shape
    )

# CONCATENAR TODOS OS DRAFTS

draft_history = pd.concat(
    dfs,
    ignore_index=True
)


# OPCIONAL: REMOVER PICKS NULOS (Optei por não remover por uma estratégia de analise)

# draft_history = draft_history[
#     draft_history["pick"].notna()
# ]

# ORDENAR DADOS

draft_history = draft_history.sort_values(
    ["draft_year", "pick"]
)

# CRIAR FLAG DE DADOS DE CARREIRA

draft_history["has_career_data"] = (
    draft_history["years"].notna()
)

# INSPECIONAR RESULTADO

print("\nShape final:")
print(draft_history.shape)

print("\nInformações:")
draft_history.info()

print("\nAmostra:")
print(draft_history.head())

# SALVAR ARQUIVO FINAL

os.makedirs(
    "data/processed",
    exist_ok=True
)

draft_history.to_csv(
    "data/processed/draft_history.csv",
    index=False
)

print(
    "\nArquivo salvo em:"
    " data/processed/draft_history.csv"
)

# CATEGORIAS (DIM)

import pandas as pd

draft_history = pd.read_csv(
    "draft_history.csv"
)

print(draft_history.shape)

draft_history.head()

# DIM DOS TIMES DA NBA

team_mapping = {
    "ATL": "Atlanta Hawks",
    "BOS": "Boston Celtics",
    "BRK": "Brooklyn Nets",
    "CHI": "Chicago Bulls",
    "CHO": "Charlotte Hornets",
    "CLE": "Cleveland Cavaliers",
    "DAL": "Dallas Mavericks",
    "DEN": "Denver Nuggets",
    "DET": "Detroit Pistons",
    "GSW": "Golden State Warriors",
    "HOU": "Houston Rockets",
    "IND": "Indiana Pacers",
    "LAC": "Los Angeles Clippers",
    "LAL": "Los Angeles Lakers",
    "MEM": "Memphis Grizzlies",
    "MIA": "Miami Heat",
    "MIL": "Milwaukee Bucks",
    "MIN": "Minnesota Timberwolves",
    "NOP": "New Orleans Pelicans",
    "NYK": "New York Knicks",
    "OKC": "Oklahoma City Thunder",
    "ORL": "Orlando Magic",
    "PHI": "Philadelphia 76ers",
    "PHO": "Phoenix Suns",
    "POR": "Portland Trail Blazers",
    "SAC": "Sacramento Kings",
    "SAS": "San Antonio Spurs",
    "TOR": "Toronto Raptors",
    "UTA": "Utah Jazz",
    "WAS": "Washington Wizards"
}

dim_team = pd.DataFrame(
    list(team_mapping.items()),
    columns=[
        "team_code",
        "team_name"
    ]
)

# DIM DAS FACULDADES

dim_college = (
    draft_history[
        ["college"]
    ]
    .drop_duplicates()
    .sort_values("college")
)

dim_college["logo_url"] = ""

# DONWLOAD DOS DIMS

dim_team.to_csv(
    "dim_team.csv",
    index=False
)

dim_college.to_csv(
    "dim_college.csv",
    index=False
)

 # !pip install nba_api unidecode

import pandas as pd

from nba_api.stats.static import players

from unidecode import unidecode

# CRIAR DIM_PLAYER

dim_player = (
    draft_history[
        ["player"]
    ]
    .drop_duplicates()
    .dropna()
    .reset_index(drop=True)
)

print(
    f"Jogadores únicos: {len(dim_player)}"
)

dim_player.head()

# BAIXAR JOGADORES NBA

nba_players = players.get_players()

players_df = pd.DataFrame(
    nba_players
)

print(players_df.shape)

players_df.head()

# PADRONIZAR NOMES

dim_player["player_clean"] = (
    dim_player["player"]
    .apply(unidecode)
    .str.lower()
    .str.strip()
)

players_df["player_clean"] = (
    players_df["full_name"]
    .apply(unidecode)
    .str.lower()
    .str.strip()
)

# CRUZAR COM NBA API

dim_player = dim_player.merge(
    players_df[
        [
            "id",
            "full_name",
            "player_clean"
        ]
    ],
    on="player_clean",
    how="left"
)

print(dim_player.head())

dim_player = dim_player.rename(
    columns={
        "id": "player_id"
    }
)

# GERAR FOTO

dim_player["photo_url"] = (
    "https://cdn.nba.com/headshots/nba/latest/1040x760/"
    + dim_player["player_id"].astype("Int64").astype(str)
    + ".png"
)

dim_player[
    [
        "player",
        "player_id",
        "photo_url"
    ]
].head()

print(
    "IDs encontrados:",
    dim_player["player_id"].notna().sum()
)

print(
    "IDs faltantes:",
    dim_player["player_id"].isna().sum()
)

import os

os.makedirs(
    "data/dimensions",
    exist_ok=True
)

dim_player.to_csv(
    "data/dimensions/dim_player.csv",
    index=False
)

print(
    "dim_player.csv salvo!"
)

import os

os.makedirs(
    "data/dimensions",
    exist_ok=True
)

dim_player.to_csv(
    "data/dimensions/dim_player.csv",
    index=False
)

print(
    "dim_player.csv salvo!"
)

dim_player[
    dim_player["player"]
    .str.contains(
        "Doncic",
        case=False,
        na=False
    )
]

# Lendo arquivo CSV

import pandas as pd

players = pd.read_csv("dim_player.csv")

players.head()

from nba_api.stats.static import players as nba_players
from nba_api.stats.endpoints import commonplayerinfo
import pandas as pd
import time

# LOOP DE ENRIQUECIMENTO

nationalities = []
positions = []
heights = []
weights = []

for player_id in players["player_id"]:

    try:

        info = commonplayerinfo.CommonPlayerInfo(
            player_id=int(player_id)
        )

        df_info = info.get_data_frames()[0]

        nationalities.append(
            df_info.loc[0, "COUNTRY"]
        )

        positions.append(
            df_info.loc[0, "POSITION"]
        )

        heights.append(
            df_info.loc[0, "HEIGHT"]
        )

        weights.append(
            df_info.loc[0, "WEIGHT"]
        )

        print(f"OK {player_id}")

    except:

        nationalities.append(None)
        positions.append(None)
        heights.append(None)
        weights.append(None)

        print(f"Erro {player_id}")

    time.sleep(0.6)

    # ADICIONANDO AS COLUNAS

players["nationality"] = nationalities
players["position"] = positions
players["height"] = heights
players["weight"] = weights

# TRANSFORMANDO AS COLUNAS

def height_to_cm(height):

    try:

        feet, inches = height.split("-")

        return round(
            (int(feet) * 30.48)
            +
            (int(inches) * 2.54)
        )

    except:
        return None

players["height_cm"] = (
    players["height"]
    .apply(height_to_cm)
)

# TRADUZINDO POSIÇÕES

position_map = {

    "Guard": "Armador",
    "Point Guard": "Armador",

    "Shooting Guard": "Ala-Armador",

    "Small Forward": "Ala",

    "Power Forward": "Ala-Pivô",

    "Center": "Pivô",

    "Forward": "Ala",

    "Forward-Center": "Ala-Pivô",

    "Guard-Forward": "Ala-Armador"
}

players["position_pt"] = (
    players["position"]
    .map(position_map)
)

# MERGE COM DRAFT_HISTORY

draft = pd.read_csv(
    "draft_history.csv"
)

players = players.merge(

    draft[
        [
            "player",
            "draft_year"
        ]
    ],

    on="player",
    how="left"
)

# SALVAR ARQUIVO FINAL

players.to_csv(
    "dim_players_enriched.csv",
    index=False
)

print("Arquivo salvo!")

# PROSPECTOS DE 2026

import pandas as pd

prospects = pd.DataFrame(
    [
        [1, "AJ Dybantsa", "SF", "USA", "BYU", 1],
        [2, "Darryn Peterson", "SG/PG", "USA", "Kansas", 2],
        [3, "Cameron Boozer", "PF", "USA", "Duke", 3],
        [4, "Caleb Wilson", "SF/PF", "USA", "North Carolina", 4],
        [5, "Keaton Wagler", "SG", "USA", "Illinois", 5],
        [6, "Darius Acuff Jr.", "PG", "USA", "Arkansas", 6],
        [7, "Kingston Flemings", "PG", "USA", "Houston", 7],
        [8, "Mikel Brown Jr.", "PG", "USA", "Louisville", 8],
        [9, "Brayden Burries", "SG", "USA", "Arizona", 9],
        [10, "Nate Ament", "SF", "USA", "Tennessee", 10],
        [11, "Aday Mara", "C", "Spain", "Michigan", 11],
        [12, "Yaxel Lendeborg", "PF/C", "Dominican Republic", "Michigan", 12],
        [13, "Labaron Philon", "PG", "USA", "Alabama", 13],
        [14, "Morez Johnson Jr.", "PF/C", "USA", "Michigan", 14],
        [15, "Cameron Carr", "SG/SF", "USA", "Baylor", 15],
        [16, "Christian Anderson", "PG", "USA", "Texas Tech", 16],
        [17, "Hannes Steinbach", "PF/C", "Germany", "Washington", 17],
        [18, "Karim Lopez", "SF/PF", "Mexico", "New Zealand Breakers", 18],
        [19, "Ebuka Okorie", "PG", "Nigeria", "NBA Academy Africa", 19],
        [20, "Chris Cenac Jr.", "PF/C", "USA", "Houston", 20],
        [21, "Koa Peat", "PF", "USA", "Arizona", 21],
        [22, "Jayden Quaintance", "PF/C", "USA", "Kentucky", 22],
        [23, "Dailyn Swain", "SG/SF", "USA", "Texas", 23],
        [24, "Bennett Stirtz", "PG", "USA", "Iowa", 24],
        [25, "Dash Daniels", "SG", "Australia", "Melbourne United", 25],
        [26, "Tounde Yessoufou", "SF", "Benin", "Baylor", 26],
        [27, "Flory Bidunga", "C", "Congo", "Kansas", 27],
        [28, "Dame Sarr", "SG", "Italy", "Duke", 28],
        [29, "Patrick Ngongba", "C", "USA", "Duke", 29],
        [30, "Henri Veesaar", "C", "Estonia", "North Carolina", 30],
        
        [31, "Karter Knox", "SF", "USA", "Arkansas", 31],
        [32, "Boogie Fland", "PG", "USA", "Florida", 32],
        [33, "Isaiah Evans", "SG", "USA", "Duke", 33],
        [34, "Joson Sanon", "SG", "USA", "Arizona State", 34],
        [35, "Mouhamed Dioubate", "PF", "Guinea", "Alabama", 35],
        [36, "Tahaad Pettiford", "PG", "USA", "Auburn", 36],
        [37, "Jamir Watkins", "SF", "USA", "Florida State", 37],
        [38, "Dillon Mitchell", "SF", "USA", "Cincinnati", 38],
        [39, "JT Toppin", "PF", "USA", "Texas Tech", 39],
        [40, "Milan Momcilovic", "PF", "Serbia", "Iowa State", 40],
        [41, "Jalil Bethea", "SG", "USA", "Miami", 41],
        [42, "Coen Carr", "SF", "USA", "Michigan State", 42],
        [43, "Aden Holloway", "PG", "USA", "Alabama", 43],
        [44, "Trey Green", "PG", "USA", "Xavier", 44],
        [45, "Noah Penda", "SF", "France", "Le Mans", 45],
        [46, "Michael Ruzic", "PF", "Croatia", "Joventut", 46],
        [47, "Hugo Gonzalez", "SG", "Spain", "Real Madrid", 47],
        [48, "Bogoljub Markovic", "PF", "Serbia", "Mega Basket", 48],
        [49, "Lachlan Olbrich", "PF", "Australia", "Illawarra", 49],
        [50, "Zvonimir Ivisic", "C", "Croatia", "Illinois", 50],
        [51, "Tomislav Ivisic", "C", "Croatia", "Illinois", 51],
        [52, "Rocco Zikarsky", "C", "Australia", "Brisbane", 52],
        [53, "Magoon Gwath", "C", "USA", "San Diego State", 53],
        [54, "Alex Karaban", "SF", "USA", "Connecticut", 54],
        [55, "Baye Ndongo", "PF", "Senegal", "Georgia Tech", 55],
        [56, "Mackenzie Mgbako", "SF", "USA", "Indiana", 56],
        [57, "Dink Pate", "SG", "USA", "Mexico City Capitanes", 57],
        [58, "Tyrese Proctor", "PG", "Australia", "Duke", 58],
        [59, "Baba Miller", "SF", "Spain", "Florida Atlantic", 59],
        [60, "KJ Lewis", "SG", "USA", "Arizona", 60]
    ],
    columns=[
        "prospect_id",
        "full_name",
        "position",
        "nationality",
        "college",
        "prospect_rank"
    ]
)

prospects.to_csv(
    "dim_prospect_watchlist_2026.csv",
    index=False,
    encoding="utf-8-sig"
)

print(f"Arquivo criado com {len(prospects)} prospectos.")

