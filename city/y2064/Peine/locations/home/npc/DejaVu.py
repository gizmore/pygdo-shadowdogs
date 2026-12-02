from gdo.shadowdogs.SD_Player import SD_Player
from gdo.shadowdogs.npcs.TalkingNPC import TalkingNPC


class DejaVu(TalkingNPC):
    """
    Mein kleiner Bruder.
    Er hatte mich glaube ich sehr bewundert.
    Weil ich ihm wohl auch ein Super Spielkamerad war.
    Und er mir :)
    Wir kamen gut miteinander aus, bis ich in die Pubertät kam, waren quasi Freunde,
    bis auf Episoden auf die ich heute ganz und garnich mehr stolz bin.
    Geschwister können ganz schön grausam sein.
    """

    async def on_say(self, player: SD_Player, text: str):
        if text == 'hello':
            await self.say('sdqs_dejavu_hello')
        if text == 'home':
            await self.say('sdqs_dejavu_home')
        if text == 'work':
            await self.say('sdqs_dejavu_work')
        if text == 'weed':
            await self.say('sdqs_dejavu_weed')
