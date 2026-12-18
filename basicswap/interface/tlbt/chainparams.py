# -*- coding: utf-8 -*-

# Copyright (c) 2026 The Basicswap developers
# Distributed under the MIT software license, see the accompanying
# file LICENSE or http://www.opensource.org/licenses/mit-license.php.

from basicswap.util import COIN

params = {
    "name": "talonbit",
    "ticker": "TLBT",
    "display_name": "TalonBit",
    "rate_ids": {},  # Not traded on any rate source yet
    "message_magic": "TalonBit Signed Message:\n",
    "blocks_target": 2,  # target block time in seconds, see TalonBit chainparams.ts
    "decimal_places": 8,
    "mainnet": {
        "rpcport": 3456,
        "pubkey_address": 0x35,  # 'N'
        "script_address": 0x3F,  # 'S' (P2SH)
        "key_prefix": 0xB3,  # 'T' (WIF)
        "min_amount": COIN // 100,  # 0.01
        "max_amount": 21000000 * COIN,
        "genesis_hash": "0000059305b570fa4e0336e98d5e624c7c23c71f9cd26656365f782d6ff943d4",
    },
    # TalonBit has no separate testnet/regtest chain yet; the same prefixes are
    # listed so lookups by network name do not fail.
    "regtest": {
        "rpcport": 3456,
        "pubkey_address": 0x35,
        "script_address": 0x3F,
        "key_prefix": 0xB3,
        "min_amount": 1000,
        "max_amount": 21000000 * COIN,
        "genesis_hash": "0000059305b570fa4e0336e98d5e624c7c23c71f9cd26656365f782d6ff943d4",
    },
}
