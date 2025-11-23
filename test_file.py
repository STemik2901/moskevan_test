from aiocryptopay import AioCryptoPay, Networks

from app.core.config import CRYPTO_BOT_API_KEY

crypto = AioCryptoPay(token=CRYPTO_BOT_API_KEY, network=Networks.MAIN_NET)


async def create_invoice():
    invoice = await crypto.create_invoice(
                    currency_type='fiat',
                    fiat='USD',
                    amount=0.1,
                    accepted_assets='USDT, TON, SOL, BTC, ETH, BNB, USDC'
                )

    print(invoice)

create_invoice()
