# simulateur.py - serveur OPC UA simulant la remplisseuse de la ligne 1
import asyncio
import math
import random
from asyncua import Server, ua


async def main():
    serveur = Server()
    await serveur.init()
    serveur.set_endpoint("opc.tcp://0.0.0.0:4840/plateau/")
    serveur.set_server_name("Simulateur Eaux du Plateau")

    idx = await serveur.register_namespace("urn:eauxduplateau:ligne1")
    machine = await serveur.nodes.objects.add_object(idx, "Remplisseuse_L1")

    pression = await machine.add_variable(idx, "Pression_bar", 4.0)
    temperature = await machine.add_variable(idx, "Temperature_C", 18.0)
    cadence = await machine.add_variable(idx, "Cadence_bph", 12000)
    compteur = await machine.add_variable(idx, "Compteur_Total", 0, ua.VariantType.UInt32)
    etat = await machine.add_variable(idx, "Etat", "MARCHE")

    print("Serveur prêt sur opc.tcp://localhost:4840/plateau/")
    t = 0
    async with serveur:
        while True:
            await asyncio.sleep(1)
            t += 1
            en_marche = (t % 300) < 270  # arrêt de 30 s toutes les 5 min
            await etat.write_value("MARCHE" if en_marche else "ARRET")
            await pression.write_value(
                round(4 + 0.3 * math.sin(t / 20) + random.uniform(-0.05, 0.05), 2)
            )
            await temperature.write_value(round(18 + random.uniform(-0.2, 0.2), 1))
            bph = random.randint(11500, 12200) if en_marche else 0
            await cadence.write_value(bph)
            total = await compteur.read_value()
            await compteur.write_value(
                ua.Variant(total + bph // 3600, ua.VariantType.UInt32)
            )


if __name__ == "__main__":
    asyncio.run(main())
