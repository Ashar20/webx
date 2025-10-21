import os

# === ASI / Agentverse ===
ASI_ONE_API_KEY     = os.getenv("ASI_ONE_API_KEY", "")
AGENTVERSE_API_KEY  = os.getenv("AGENTVERSE_API_KEY", "")

# === Blockchain ===
RPC_URL             = os.getenv("RPC_URL", "")
CHAIN_ID            = int(os.getenv("CHAIN_ID", "1"))
DEBATE_FACTORY_ADDRESS = os.getenv("DEBATE_FACTORY_ADDRESS", "")
DEBATE_ROOM_ADDRESS    = os.getenv("DEBATE_ROOM_ADDRESS", "")

# === IPFS ===
IPFS_GATEWAY        = os.getenv("IPFS_GATEWAY", "https://ipfs.io/ipfs/")

# === Agent Wallet Keys ===
PRIVATE_KEY_MODERATOR = os.getenv("PRIVATE_KEY_MODERATOR", "")
PRIVATE_KEY_CLERK     = os.getenv("PRIVATE_KEY_CLERK", "")
PRIVATE_KEY_JUDGE     = os.getenv("PRIVATE_KEY_JUDGE", "")
PRIVATE_KEY_BAILIFF   = os.getenv("PRIVATE_KEY_BAILIFF", "")

# === Frontend ===
NEXT_PUBLIC_RPC_URL = os.getenv("NEXT_PUBLIC_RPC_URL", "")
NEXT_PUBLIC_CHAIN_ID = os.getenv("NEXT_PUBLIC_CHAIN_ID", "")
NEXT_PUBLIC_DEBATE_ROOM_ADDRESS = os.getenv("NEXT_PUBLIC_DEBATE_ROOM_ADDRESS", "")
NEXT_PUBLIC_ENVIO_GRAPHQL = os.getenv("NEXT_PUBLIC_ENVIO_GRAPHQL", "")
