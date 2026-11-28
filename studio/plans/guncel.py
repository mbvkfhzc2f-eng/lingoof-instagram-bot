#!/usr/bin/env python3
"""29 Kasım – 31 Aralık 2026: güncel içerik planı (32 Instagram Reels + 14 carousel; Threads'e ek 1 video + 1 carousel).

Neden: Kuyruktaki Aralık planı ("I am agree", "I have 25 years", "bored/boring", "in/on/at", "sympathetic",
"Kolay gelsin → Let it come easy" gibi) Türkçe İngilizce sayfalarında binlerce kez paylaşılmış klasik örneklerle doluydu.
Bu plan onların yerine gerçek, güncel ve işe yarayan içerik koyar (kurallar: ICERIK_STANDARDI.md):

- 2026'nın gerçek İngilizcesi: sözlüklerin 2026 seçimleri (Cambridge: human, Collins: mogging, Dictionary.com: maxxing,
  kısa listede unc, izlenecek kelime FOBO) ve gündelik Gen Z kullanımları (cooked, locked in, it's giving, touch grass…).
- Hedef kitlenin şu anki gerçek durumları: Work & Travel 2027 işveren mülakatı ve vize görüşmesi, Erasmus 2027–28
  başvurusu, online ders/staj toplantısı, iş e-postası, mesajlaşma.
- Ders kitabında olmayan, native'in gerçekten kullandığı ince anlamlar (I'm good = hayır sağ ol, Cheers = sağ ol, k.).
- Türkçeden gelen ve modern hayatta yapılan hatalar (dönüş yapmak → return, ses atmak → throw, ev arkadaşı → home friend,
  -e kadar → until), ezberlenmiş başlangıç hataları değil.

Çıktılar: plans/guncel.json (render.py girdisi) ve plans/guncel_posts.json (Instagram gönderileri).
Her gönderi kuyruktaki aynı slotun yerini alır (eski gönderi "hold" olur; müzik ve deneme ayarı eskisinden alınır).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
IG_POSTS = Path('/home/claude/lingoof-instagram-bot/posts.json')

TAGS = {
    'guncel': '#güncelingilizce #ingilizcekelime #ingilizceöğren #lingoof',
    'nasil': '#ingilizcenasıldenir #günlükingilizce #ingilizceöğren #lingoof',
    'konusma': '#ingilizcekonuşma #günlükingilizce #ingilizceöğren #lingoof',
    'is': '#işingilizcesi #ingilizceöğren #ingilizcekonuşma #lingoof',
    'wat': '#workandtravel #ingilizcemülakat #ingilizceöğren #lingoof',
    'erasmus': '#erasmus #yurtdışındaeğitim #ingilizcekonuşma #lingoof',
    'yurtdisi': '#yurtdışı #erasmus #ingilizcekonuşma #lingoof',
    'seviye': '#ingilizceseviye #ingilizcekonuşma #ingilizceöğren #lingoof',
    'yeniyil': '#yeniyıl #ingilizceöğren #günlükingilizce #lingoof',
    'urun': '#ingilizceöğren #ingilizceuygulama #günlükingilizce #lingoof',
}
P_HATA = "LINGOOF'ta hata yap, Goof nedenini Türkçe açıklasın. Ücretsiz indir, link profilde."
P_GENEL = "LINGOOF: A1'den C1'e İngilizce, Goof'la sesli prova. Ücretsiz indir, link profilde."
P_YURT = "Erasmus+, Work & Travel ve iş görüşmesi yolları LINGOOF'ta: önce hazırlan, sonra Goof'la prova yap. Link profilde."
OK = "<b style='color:var(--ok-l)'>{}</b>"


def plain(s):
    return re.sub(r'<[^>]+>', '', s).replace('&nbsp;', ' ').strip()


def cap(lines, tags, product=None):
    body = '\n'.join(lines).strip()
    if product:
        body += '\n\n' + product
    return body + '\n\n' + TAGS[tags]


R, C = [], []


def reel(slot, item, caption, title):
    """slot: (yerini aldığı Instagram gönderisi n'i, tarih, saat) · None: yalnızca Threads"""
    R.append({'slot': slot, 'item': item, 'caption': caption, 'title': title})


def car(slot, item, caption, title):
    C.append({'slot': slot, 'item': item, 'caption': caption, 'title': title})


def items(*rows):
    out = []
    for r in rows:
        d = {'when': r[0], 'en': r[1], 'tr': r[2]}
        if len(r) > 3 and r[3]:
            d['reply' if r[3].startswith('R:') else 'tip'] = r[3][2:].strip()
        out.append(d)
    return out


# ================= REELS =================

reel((103, '2026-11-29', '19:30'), {
    'id': 'g01-quiz-mogging', 'template': 'quiz', 'badge': 'YILIN KELİMESİ 2026',
    'hook': "‘Mogging’<br><em>ne demek?</em>",
    'options': ['Birini gölgede bırakmak', 'Birini soymak'], 'answer': 0,
    'explain': "<b>mogging</b> = birini gölgede bırakmak. Collins'in 2026 kelimesi.",
    'cover': "‘Mogging’<br><em>ne demek?</em>"},
    cap(["Collins Sözlüğü 2026'nın kelimesini seçti: mogging 🏆",
         "Anlamı: birini ya da bir şeyi gölgede bırakmak, fark atmak. Çoğu zaman şakayla söylenir:",
         "“Her new phone mogs mine.” = Onun yeni telefonu benimkine fark atıyor.",
         "Soygun anlamındaki mugging ile karıştırma 😅",
         "", "Daha önce duymuş muydun? A mı B mi, yorumlara yaz 👇"], 'guncel'), 'Mogging (Collins 2026)')

reel((104, '2026-11-30', '19:30'), {
    'id': 'g02-pov-mulakat', 'template': 'pov',
    'hook': "POV: Work & Travel<br><em>mülakatındasın</em>", 'hook_size': 96,
    'them_name': 'İŞVEREN · ZOOM', 'them_avatar': 'char_role_a', 'them': 'So, tell me about yourself.',
    'wrong_tag': 'EZBER CEVAP', 'wrong': "My name is Ece. I'm 21.",
    'right_tag': 'DOĞAL CEVAP', 'right': 'I study tourism and love teamwork!',
    'explain': 'Ne yaptığını ve <b>neden uygun</b> olduğunu anlat.',
    'cover': 'Mülakatta<br><em>ilk cümle</em>'},
    cap(["Work & Travel 2027 işveren mülakatının ilk sorusu çoğu zaman bu: “Tell me about yourself.” 🎤",
         "Adını ve yaşını saymak ezber gibi duruyor. Ne okuduğunu ve neden bu işe uygun olduğunu söyle:",
         "“I study tourism, and I love working in a team!”",
         "", "Mülakatı yaklaşan arkadaşına gönder 📌 Sen ilk cümleni nasıl kurardın? Yorumlara yaz."], 'wat', P_YURT),
    'W&T mülakat: Tell me about yourself')

reel((106, '2026-12-01', '20:30'), {
    'id': 'g03-quiz-cooked', 'template': 'quiz',
    'hook': "‘I'm cooked’<br><em>ne demek?</em>",
    'options': ['Yemek yaptım.', 'Yandım, işim bitti.'], 'answer': 1,
    'explain': "<b>I'm cooked</b> = yandım, işim bitti. Sınav sabahı çok duyarsın.",
    'cover': "‘I'm cooked’<br><em>ne demek?</em>"},
    cap(["“I'm cooked” yemek yaptım demek değil 🍳",
         "Gen Z İngilizcesinde “yandım, işim bitti” demek: “The exam is tomorrow and I haven't started. I'm cooked.”",
         "Yorgunluk için de olur: “Long day. I'm cooked.”",
         "", "3 saniyede bildin mi? Bu hafta en son ne zaman “I'm cooked” dedin? 👇"], 'guncel'), "I'm cooked")

reel((107, '2026-12-02', '19:30'), {
    'id': 'g04-urun-mute', 'template': 'urun', 'hook': 'Yanlış seç.<br><em>Goof açıklasın.</em>',
    'sentence': "Sorry, you're <span class='blank'></span> mute!", 'options': ['on', 'in', 'at'], 'pick': 1, 'right': 0,
    'fix': "Sorry, you're " + OK.format('on') + " mute!",
    'explain': 'Mikrofon kapalıysa: <b>on mute</b>. Dilsiz demek değil!', 'scene': 'scene_internet',
    'cover': "Toplantıda<br><em>‘on mute’</em>"},
    cap(["Online derste biri “You're on mute!” derse dilsiz olduğunu söylemiyor 😅 Mikrofonun kapalı demek.",
         "Edat: on mute (in mute değil). Mikrofonu açınca: “Sorry, I was on mute.”",
         "", "LINGOOF'ta yanlış şıkkı seçince Goof nedenini hemen Türkçe açıklıyor. Hata yap. Düzelt. Devam et. "
         "A1'den C1'e, ilk dersler ücretsiz: link profilde 📲"], 'urun'), 'Uygulamada: on mute')

reel((109, '2026-12-03', '20:30'), {
    'id': 'g05-nasil-nazar', 'template': 'nasil',
    'hook': "‘Nazar değmesin’<br><em>nasıl denir?</em>", 'literal': 'Let the evil eye not touch!',
    'options': [{'en': 'Knock on wood!', 'tr': "ABD'de"},
                {'en': 'Touch wood!', 'tr': "İngiltere'de"},
                {'en': "Don't jinx it!", 'tr': 'Uğursuzluk getirme!'}],
    'cover': "‘Nazar değmesin’<br><em>nasıl denir?</em>"},
    cap(["“Nazar değmesin” İngilizcede nasıl denir? 🧿",
         "Kelimesi kelimesine çevirirsen kimse anlamaz. Native böyle der:",
         "Knock on wood! (ABD) · Touch wood! (İngiltere) · Don't jinx it! (Uğursuzluk getirme!)",
         "“My exams have gone well so far, knock on wood!”",
         "", "Kaydet 📌 Hangi Türkçe ifadenin İngilizcesini merak ediyorsun? Yorumlara yaz, sıradaki video o olsun."], 'nasil'),
    'Nazar değmesin')

reel((110, '2026-12-04', '19:30'), {
    'id': 'g06-pov-down', 'template': 'pov', 'hook': "POV: Erasmus<br><em>grup sohbeti</em>",
    'them_name': 'LEO · GRUP SOHBETİ', 'them_avatar': 'char_leo', 'them': "Pizza tonight. Who's down?",
    'wrong_tag': 'YANLIŞ ANLADI', 'wrong': "Down? I'm upstairs in my room.",
    'right': "I'm down! What time?",
    'explain': "<b>I'm down</b> = varım! Davete katılmanın en doğal yolu.",
    'cover': "‘Who's down?’<br><em>deyince</em>"},
    cap(["Grup sohbetine “Who's down?” yazıldı. Aşağıda mısın diye sormuyorlar 😄",
         "Who's down? = Kim var? Katılıyorsan: I'm down! (Varım!) Katılmıyorsan: I'll pass this time.",
         "", "Erasmus'a gidecek arkadaşına gönder 👇 Sen en son neye “I'm down!” dedin?"], 'yurtdisi'), "I'm down")

reel((112, '2026-12-05', '20:30'), {
    'id': 'g07-hata-return', 'template': 'hata', 'hook': 'İş yerinde<br><em>bunu söyleme.</em>', 'goof_size': 340,
    'wrong': "I'll return you later.", 'fix': "I'll get back to you later.",
    'explain': "Dönüş yaparım: <b>I'll get back to you</b>. <b>return</b> değil.",
    'cover': "“I'll return you”<br><em>deme</em>"},
    cap(["“Size dönüş yapacağım” derken “I'll return you” deme 🙅 return birini değil, bir şeyi iade etmek demek.",
         "Doğrusu: I'll get back to you after the meeting.",
         "E-postada da: Sorry for the late reply. (late return değil!)",
         "", "Stajda ya da işte bunu söyleyen arkadaşına gönder 😅 Hangi plaza cümlesini çevirmekte zorlanıyorsun?"],
        'is', P_HATA), "I'll get back to you")

reel((113, '2026-12-06', '19:30'), {
    'id': 'g08-quiz-imgood', 'template': 'quiz', 'hook': "‘More coffee?’<br><em>‘I'm good.’</em>",
    'options': ['Evet, isterim.', 'Hayır, sağ ol.'], 'answer': 1,
    'explain': "Teklife <b>I'm good</b> = hayır, gerek yok. İstiyorsan: <b>Yes, please!</b>",
    'cover': "‘I'm good’<br><em>evet mi, hayır mı?</em>"},
    cap(["Garson “More coffee?” diye sordu, sen “I'm good!” dedin. Kahve gelir mi? ☕",
         "Gelmez 😄 Bir teklife “I'm good” demek “Hayır, teşekkürler, gerek yok” demek. İstiyorsan: Yes, please!",
         "Arkadaşın “Want some?” derse de aynı: I'm good = almayayım.",
         "", "A mı B mi? Yorumlara yaz 👇 Yurt dışına gidecek arkadaşına gönder."], 'yurtdisi'), "I'm good = hayır")

reel((114, '2026-12-07', '19:30'), {
    'id': 'g09-pov-offline', 'template': 'pov', 'hook': "POV: Teams<br><em>toplantısındasın</em>", 'hook_size': 100,
    'them_name': 'MÜDÜRÜN · TEAMS', 'them_avatar': 'char_role_a', 'them': "Let's take this offline.",
    'wrong_tag': 'YANLIŞ ANLADI', 'wrong': 'Okay, turning off my Wi-Fi!',
    'right': "Sure, let's talk after the call.",
    'explain': '<b>Take this offline</b> = bunu sonra ayrıca konuşalım.',
    'cover': "‘Take this offline’<br><em>deyince</em>"},
    cap(["Toplantıda müdürün “Let's take this offline” dedi. İnterneti kapatman gerekmiyor 😄",
         "Anlamı: Bu konuyu şimdi değil, toplantıdan sonra ayrıca konuşalım.",
         "Cevap: Sure, let's talk after the call.",
         "", "Online toplantıda en çok hangi İngilizce cümleyi duyuyorsun? Yorumlara yaz, açıklayalım 👇"], 'is', P_GENEL),
    'Take this offline')

reel((116, '2026-12-08', '20:30'), {
    'id': 'g10-vs-2026', 'template': 'vs', 'badge': 'DERS KİTABI vs 2026', 'hook': 'Ders kitabı<br>vs <em>2026</em>', 'tr_label': 'DERS KİTABI', 'na_label': '2026',
    'rounds': [{'ctx': '‘Çok iyiydi!’', 'tr': 'It was very good.', 'na': 'That slaps!'},
               {'ctx': '‘Yalan söylüyorsun!’', 'tr': 'You are lying.', 'na': "That's cap!"},
               {'ctx': '‘Tam odaklandım’', 'tr': 'I am very focused.', 'na': "I'm locked in."}],
    'cover': 'Ders kitabı<br><em>vs 2026</em>'},
    cap(["Ders kitabı İngilizcesi vs 2026 İngilizcesi 📘📱",
         "Çok iyiydi: It was very good. → That slaps! (şarkı, yemek)",
         "Yalan: You are lying. → That's cap! (Yalansız: no cap)",
         "Odaklandım: I'm very focused. → I'm locked in.",
         "Not: Bunlar arkadaş arasında; mülakatta ders kitabı daha güvenli 😄",
         "", "Hangisini dizide duymuştun? 👇"], 'guncel'), 'Ders kitabı vs 2026')

reel((117, '2026-12-09', '19:30'), {
    'id': 'g11-hata-voice', 'template': 'hata', 'hook': 'Bu mesajda<br><em>2 hata</em> var.',
    'wrong': 'Let me throw you a voice.', 'fix': 'Let me send you a voice note.',
    'explain': 'Ses atmak: <b>send a voice note</b>. <b>throw</b> değil!',
    'cover': "‘Ses atarım’<br><em>derken dikkat</em>"},
    cap(["“Sana ses atarım” derken “throw” deme 😄 İngilizcede sesli mesaj atılmaz, gönderilir:",
         "Let me send you a voice note. (ABD'de daha çok: voice message)",
         "Konum için de aynı: “Konum at” = Drop me a pin!",
         "", "Hep ses atan arkadaşına gönder 🎙️ Sen yazmayı mı seversin, ses atmayı mı?"], 'guncel', P_HATA),
    'Ses atmak: voice note')

reel((119, '2026-12-10', '20:30'), {
    'id': 'g12-quiz-giving', 'template': 'quiz', 'hook': "‘It's giving…’<br><em>ne demek?</em>",
    'options': ['…veriyor.', '…havası var.'], 'answer': 1,
    'explain': "<b>It's giving 90s</b> = tam 90'lar havası. Kıyafet, mekân, her şey için.",
    'cover': "‘It's giving…’<br><em>ne demek?</em>"},
    cap(["“It's giving…” “veriyor” demek değil 😄",
         "Bir şeyin havasını anlatır: “This outfit is giving 90s.” = Bu kombin tam 90'lar.",
         "Tek başına da olur: “It's giving main character.” = Başrol enerjisi var.",
         "", "Bugünkü kombinini İngilizce anlatsan ne derdin? Yorumlara yaz 👇"], 'guncel'), "It's giving")

reel((120, '2026-12-11', '19:30'), {
    'id': 'g13-nasil-bittim', 'template': 'nasil', 'hook': "‘Bittim’<br><em>nasıl denir?</em>", 'literal': 'I finished!',
    'options': [{'en': "I'm dead!", 'tr': 'Gülmekten bittim'},
                {'en': "I'm exhausted.", 'tr': 'Yorgunluktan bittim'},
                {'en': "I'm cooked.", 'tr': 'Yandım, işim bitti'}],
    'cover': "‘Bittim’<br><em>nasıl denir?</em>"},
    cap(["“Bittim” İngilizcede tek kelime değil, üç ayrı cümle 😅",
         "Gülmekten bittim: I'm dead! 💀",
         "Yorgunluktan bittim: I'm exhausted.",
         "Yandım, işim bitti: I'm cooked.",
         "“I finished!” dersen sadece işini bitirmiş olursun.",
         "", "Kaydet 📌 Bu hafta hangisi sendin: 1, 2, 3? 👇"], 'nasil'), 'Bittim')

reel((122, '2026-12-12', '20:30'), {
    'id': 'g14-pov-unc', 'template': 'pov', 'badge': 'POV · GEN Z', 'hook': "POV: Stajyer sana<br><em>‘unc’ dedi</em>",
    'them_name': 'MAYA · STAJYER', 'them_avatar': 'char_maya', 'them': 'Okay unc, whatever you say.',
    'wrong_tag': 'YANLIŞ ANLADI', 'wrong': "I'm not your uncle!", 'right': "Unc? I'm literally 27!",
    'explain': "<b>unc</b> = amca; 'eski kafalı, yaşlı' diye takılmak.",
    'cover': "Sana ‘unc’<br><em>dediler mi?</em>"},
    cap(["Biri sana “unc” dediyse amcası olduğunu düşünmüyor 😄",
         "unc = uncle'ın kısası; birini “eski kafalı, yaşı geçmiş” diye tatlı tatlı iğnelemek. Dictionary.com'un 2026 yılın kelimesi kısa listesindeydi.",
         "Cevap: Unc? I'm literally 27!",
         "", "Sana en son kim “yaşlandın” dedi? 😅 Etiketle 👇"], 'guncel'), 'unc')

reel((123, '2026-12-13', '19:30'), {
    'id': 'g15-urun-experience', 'template': 'urun', 'hook': 'Mülakat cümlesi.<br><em>Goof düzeltsin.</em>',
    'sentence': "I have experience <span class='blank'></span> sales.", 'options': ['in', 'about', 'at'], 'pick': 1, 'right': 0,
    'fix': 'I have experience ' + OK.format('in') + ' sales.',
    'explain': 'Deneyim alanı: <b>experience in</b>. <b>about</b> değil.', 'scene': 'scene_career',
    'features': ['Her hata Türkçe açıklanır', "Goof'la sesli prova", 'Work & Travel yolu'],
    'cover': 'Mülakatta<br><em>tek kelime</em>'},
    cap(["Work & Travel ya da iş mülakatında: “experience about sales” mı, “in” mi? 🎤",
         "Doğrusu: I have experience in sales. Deneyimin alanı in ile söylenir: experience in customer service, in teaching.",
         "", "LINGOOF'ta Work & Travel ve iş görüşmesi yolları var: yanlış yaparsan Goof nedenini Türkçe açıklıyor, "
         "sonra Goof'la sesli prova. İlk dersler ücretsiz, link profilde 📲"], 'urun'), 'Uygulamada: experience in')

reel((124, '2026-12-14', '19:30'), {
    'id': 'g16-quiz-fobo', 'template': 'quiz', 'badge': 'YENİ KELİME', 'hook': "‘FOBO’ <em>ne demek?</em>",
    'options': ['Offline kalma korkusu', 'Gereksiz kalma korkusu'], 'answer': 1,
    'explain': '<b>FOBO</b> = fear of becoming obsolete: yapay zekâyla gereksiz kalma korkusu.',
    'cover': "FOMO değil,<br><em>FOBO</em>"},
    cap(["FOMO'yu biliyorsun: fear of missing out, bir şeyleri kaçırma korkusu. Peki FOBO? 🤖",
         "FOBO = fear of becoming obsolete: işini yapay zekânın yapacağı, gereksiz kalma korkusu.",
         "Cambridge Dictionary, 2026 yılın kelimesini (human) açıklarken FOBO'yu izlenecek kelimeler arasında saydı.",
         "", "Sende FOBO var mı? Yorumlara yaz 👇"], 'guncel'), 'FOBO')

reel((126, '2026-12-15', '20:30'), {
    'id': 'g17-nasil-lafsokmak', 'template': 'nasil', 'hook': "‘Laf sokmak’<br><em>nasıl denir?</em>", 'literal': 'Insert a word!', 'hook_size': 100,
    'options': [{'en': 'She threw shade.', 'tr': 'Bana laf soktu.'},
                {'en': 'Was that a dig?', 'tr': 'Laf mı soktun?'},
                {'en': 'No shade, but…', 'tr': 'Alınma ama…'}],
    'cover': "‘Laf sokmak’<br><em>nasıl denir?</em>"},
    cap(["“Laf sokmak” İngilizcede “insert a word” değil 😄",
         "Bana laf soktu: She threw shade at me. (kısaca: She threw shade.)",
         "Laf mı soktun?: Was that a dig?",
         "Alınma ama… (laf sokmak gibi olmasın): No shade, but…",
         "", "Kaydet 📌 Sana en son kim laf soktu? İngilizce anlat 👇"], 'nasil'), 'Laf sokmak')

reel((127, '2026-12-16', '19:30'), {
    'id': 'g18-pov-email', 'template': 'pov', 'hook': "POV: Hocandan<br><em>e-posta geldi</em>",
    'them_name': 'PROF. CARTER · E-POSTA', 'them_avatar': 'char_role_b', 'them': 'Per my last email, the deadline was Friday.',
    'wrong_tag': 'YANLIŞ ANLADI', 'wrong': 'Thanks for the reminder!', 'right_tag': 'DOĞRU CEVAP', 'right': "So sorry! I'll send it today.",
    'explain': "<b>Per my last email</b> = 'zaten yazmıştım'. Kibar ama sinirli.",
    'cover': "‘Per my last email’<br><em>gelirse</em>"},
    cap(["E-postada “Per my last email” görürsen teşekkür etme 😬",
         "Kibar görünür ama anlamı: “Zaten yazmıştım, okumadın mı?”",
         "Doğru cevap: So sorry! I'll send it today.",
         "Benzerleri: As previously mentioned… · Just a gentle reminder…",
         "", "Okul ya da iş e-postalarında en çok hangi kalıp kafanı karıştırıyor? 👇"], 'is'), 'Per my last email')

reel((129, '2026-12-17', '20:30'), {
    'id': 'g19-quiz-grass', 'template': 'quiz', 'hook': "‘Go touch grass’<br><em>ne demek?</em>",
    'options': ['Çimlere dokun.', 'Ekranı bırak, dışarı çık.'], 'answer': 1,
    'explain': '<b>Touch grass</b> = ekrandan kafanı kaldır, dışarı çık.',
    'cover': "‘Go touch grass’<br><em>ne demek?</em>"},
    cap(["Biri sana “Go touch grass” dediyse bahçeye çağırmıyor 🌱",
         "Anlamı: İnternetten biraz uzaklaş, dışarı çık, gerçek hayata dön. Çoğu zaman internette fazla tartışana söylenir.",
         "“You've been online for nine hours. Go touch grass.”",
         "", "En son ne zaman telefonsuz dışarı çıktın? 😅 👇"], 'guncel'), 'Touch grass')

reel((130, '2026-12-18', '19:30'), {
    'id': 'g20-hata-by', 'template': 'hata', 'hook': 'Teslim tarihi<br><em>yanlış gitmesin.</em>', 'goof_size': 340,
    'wrong': 'Can you send it until Friday?', 'fix': 'Can you send it by Friday?',
    'explain': 'Son tarih için <b>by</b>. <b>until</b> süren işler için.',
    'cover': "‘Cuma'ya kadar’<br><em>until mi?</em>"},
    cap(["“Cuma'ya kadar gönderir misin?” derken until değil by kullan 📅",
         "Son tarih: Can you send it by Friday? (en geç cuma)",
         "Süren durum: I'm in the office until 6. (6'ya kadar buradayım)",
         "until ile gönder dersen, cumaya kadar durmadan göndermen gerekir 😄",
         "", "Ödev ya da iş teslimi olan arkadaşına gönder 👇"], 'is', P_HATA), 'by Friday')

reel((132, '2026-12-19', '20:30'), {
    'id': 'g21-nasil-gaz', 'template': 'nasil', 'hook': "‘Beni gaza getir’<br><em>nasıl denir?</em>", 'literal': 'Bring me to gas!',
    'options': [{'en': 'Hype me up!', 'tr': 'Beni gaza getir!'},
                {'en': "You're gassing me up!", 'tr': 'Gaza getiriyorsun beni!'},
                {'en': "I'm so hyped!", 'tr': 'Gaza geldim!'}],
    'cover': "‘Gaza getirmek’<br><em>nasıl denir?</em>"},
    cap(["“Beni gaza getir” İngilizcede nasıl denir? İngilizcede de “gaz” var ⛽😄",
         "Beni gaza getir: Hype me up!",
         "Gaza getiriyorsun beni (övüp duruyorsun): You're gassing me up!",
         "Gaza geldim: I'm so hyped!",
         "", "Kaydet 📌 Sınavdan önce seni kim gaza getiriyor? Etiketle 👇"], 'nasil'), 'Gaza getirmek')

reel((133, '2026-12-20', '19:30'), {
    'id': 'g22-pov-cheers', 'template': 'pov', 'hook': "POV: Londra'da<br><em>kapıyı tuttun</em>",
    'them_name': 'ALEX · İNGİLİZ', 'them_avatar': 'char_alex', 'them': 'Cheers!',
    'wrong_tag': 'YANLIŞ ANLADI', 'wrong': "Cheers? But we're not drinking!", 'right': 'No worries!',
    'explain': "İngiltere'de <b>Cheers!</b> çoğu zaman 'sağ ol' demek.",
    'cover': "‘Cheers!’<br><em>deyince</em>"},
    cap(["Londra'da kapıyı tuttun, adam “Cheers!” dedi. Kadeh kaldırmıyor 🍻",
         "İngiltere'de “Cheers!” çoğu zaman “Sağ ol!” demek: otobüste, kasada, e-postanın sonunda bile.",
         "Cevap: No worries! · You're welcome!",
         "", "İngiltere'ye gidecek arkadaşına gönder 👇"], 'yurtdisi', P_YURT), 'Cheers = sağ ol')

reel((134, '2026-12-21', '19:30'), {
    'id': 'g23-hata-flatmate', 'template': 'hata', 'hook': "Erasmus'ta<br><em>bunu söyleme.</em>",
    'wrong': 'I live with my home friend.', 'fix': 'I live with my flatmate.',
    'explain': 'Ev arkadaşı: <b>flatmate</b> (İng.), <b>roommate</b> (ABD).',
    'cover': "‘Ev arkadaşı’<br><em>home friend mi?</em>"},
    cap(["“Ev arkadaşım” derken “my home friend” deme 🏠",
         "İngiltere'de flatmate ya da housemate, ABD'de roommate. (İngiltere'de roommate, aynı odayı paylaştığın kişi.)",
         "“I live with two flatmates, one from Spain and one from Italy.”",
         "", "Erasmus'ta ev arayan arkadaşına gönder 📌 Sen kaç kişiyle yaşıyorsun? 👇"], 'erasmus'), 'Flatmate')

reel((136, '2026-12-22', '20:30'), {
    'id': 'g24-quiz-k', 'template': 'quiz', 'hook': "Mesajına<br><em>‘k.’</em> geldi.",
    'options': ['Tamam, harika!', 'Tamam. (soğuk, kırgın)'], 'answer': 1,
    'explain': 'Tek harf <b>k.</b> çoğu zaman soğuk okunur. Sıcak hali: <b>ok!</b>',
    'cover': "‘k.’<br><em>ne demek?</em>"},
    cap(["Yabancı arkadaşına uzun bir mesaj attın, cevap: “k.” 😶",
         "Mesajlaşmada tek harf ve noktalı “k.” çoğu zaman soğuk, hatta kırgın okunur. Sıcak hali: ok! · sounds good! · okayy 😊",
         "Nokta bile tonu değiştirir: “Sure.” ciddi, “Sure!” samimi.",
         "", "Sen “k.” alınca ne düşünürsün? 👇"], 'guncel'), 'k. = soğuk tamam')

reel((137, '2026-12-23', '19:30'), {
    'id': 'g25-pov-vize', 'template': 'pov', 'hook': "POV: Work & Travel<br><em>vize görüşmesi</em>",
    'them_name': 'KONSOLOSLUK', 'them_avatar': 'char_role_d', 'them': 'What will you do in the US?',
    'wrong_tag': 'PANİK CEVABI', 'wrong': 'Ehm… I will go… work… maybe travel?',
    'right_tag': 'NET CEVAP', 'right': "I'll work as a lifeguard in Virginia.",
    'explain': 'Kısa ve net söyle: ne iş, nerede.', 'cover': 'Vize görüşmesi:<br><em>ilk soru</em>'},
    cap(["Work & Travel vize görüşmesinde soru basit, panik büyük 😅 “What will you do in the US?”",
         "Uzun ve dağınık anlatma. Kısa ve net: ne iş, nerede.",
         "“I'll be working as a lifeguard in Virginia this summer.”",
         "“When will you come back?” sorusuna: “In September, before my semester starts.”",
         "", "Görüşmesi yaklaşan arkadaşına gönder 📌"], 'wat', P_YURT), 'W&T vize görüşmesi')

reel((139, '2026-12-24', '20:30'), {
    'id': 'g26-vs-b1c1', 'template': 'vs', 'badge': 'SEVİYE ATLA', 'hook': 'B1 vs <em>C1</em>', 'tr_label': 'B1', 'na_label': 'C1',
    'rounds': [{'ctx': '‘Bence…’', 'tr': 'I think…', 'na': 'If you ask me…'},
               {'ctx': '‘Çok önemli’', 'tr': 'very important', 'na': 'crucial'},
               {'ctx': '‘Bilmiyorum’', 'tr': "I don't know.", 'na': 'Let me double-check.'}],
    'cover': 'B1 mi,<br><em>C1 mi?</em>'},
    cap(["Aynı cümle, iki seviye: B1 vs C1 📈",
         "Bence: I think… → If you ask me…",
         "Çok önemli: very important → crucial",
         "Bilmiyorum: I don't know. → I'm not sure. Let me double-check.",
         "C1 zor kelimeler değil, doğru kalıplar demek.",
         "", "Mülakatta ya da sunumda hangisini kullanacaksın? 👇"], 'seviye', P_GENEL), 'B1 vs C1')

reel((140, '2026-12-25', '19:30'), {
    'id': 'g27-nasil-kiyamam', 'template': 'nasil', 'hook': "‘Kıyamam’<br><em>nasıl denir?</em>", 'literal': "I can't mince you!",
    'options': [{'en': 'Aww, bless!', 'tr': 'Tatlı bir şey görünce (İng.)'},
                {'en': 'Aww, poor thing!', 'tr': 'Birine üzülünce'},
                {'en': "That's so sweet!", 'tr': 'İncelik yapılınca'}],
    'cover': "‘Kıyamam’<br><em>nasıl denir?</em>"},
    cap(["“Kıyamam” İngilizcede nasıl denir? “I can't mince you” değil 😂",
         "Tatlı bir şey görünce: Aww, bless! (İngiltere)",
         "Birine üzülünce: Aww, poor thing!",
         "Biri incelik yapınca: That's so sweet!",
         "", "Kaydet 📌 Senin en çok “kıyamam” dediğin şey ne? 🐶👇"], 'nasil'), 'Kıyamam')

reel((142, '2026-12-26', '20:30'), {
    'id': 'g28-quiz-crashout', 'template': 'quiz', 'hook': "‘Don't crash out’<br><em>ne demek?</em>",
    'options': ['Kaza yapma.', 'Sinirlenip olay çıkarma.'], 'answer': 1,
    'explain': '<b>crash out</b> = sinirden kendini kaybedip olay çıkarmak.',
    'cover': "‘Crash out’<br><em>ne demek?</em>"},
    cap(["“Don't crash out” kaza yapma demek değil 😅",
         "Gen Z İngilizcesinde crash out = sinirden kendini kaybedip olay çıkarmak.",
         "“He crashed out over a parking spot.” = Bir park yeri yüzünden çılgına döndü.",
         "Not: İngiltere'de “I crashed out on the sofa” ise “koltukta sızıp kaldım” demek.",
         "", "En son neye crash out olmana ramak kaldı? 😄👇"], 'guncel'), 'Crash out')

reel((143, '2026-12-27', '19:30'), {
    'id': 'g29-urun-available', 'template': 'urun', 'hook': 'Tarih söyle.<br><em>Goof baksın.</em>',
    'sentence': "I'm available <span class='blank'></span> June 15.", 'options': ['from', 'since', 'at'], 'pick': 1, 'right': 0,
    'fix': "I'm available " + OK.format('from') + ' June 15.',
    'explain': 'Başlangıç tarihi: <b>from</b>. <b>since</b> değil.', 'scene': 'scene_travel',
    'features': ['Her hata Türkçe açıklanır', "Goof'la sesli prova", 'Work & Travel yolu'],
    'cover': 'Mülakatta<br><em>tarih söylemek</em>'},
    cap(["Work & Travel mülakatında hazırlanman gereken soru: “When are you available?” 📅",
         "Cevap: I'm available from June 15. (since değil!) since geçmişten bugüne süren şeyler için: I've lived here since 2020.",
         "", "LINGOOF'ta yanlış şıkta Goof nedenini Türkçe açıklar; Work & Travel ve iş görüşmesi yollarında Goof'la sesli prova "
         "yaparsın. İlk dersler ücretsiz, link profilde 📲"], 'urun'), 'Uygulamada: available from')

reel((144, '2026-12-28', '19:30'), {
    'id': 'g30-pov-sorular', 'template': 'pov', 'hook': "POV: Mülakatın<br><em>son sorusu</em>",
    'them_name': 'İŞE ALIM · ZOOM', 'them_avatar': 'char_role_c', 'them': 'Do you have any questions for us?',
    'wrong_tag': 'FIRSATI KAÇIRDI', 'wrong': 'No, thank you.', 'right_tag': 'GÜÇLÜ CEVAP',
    'right': 'Yes! What does a typical day look like?',
    'explain': "'No' deme: bir soru sor, ilgini göster.", 'cover': 'Mülakatın<br><em>son sorusu</em>'},
    cap(["Mülakatın sonunda “Do you have any questions for us?” geldi. “No, thank you” deyip kapatma 🙅",
         "Bir soru sormak ilgini gösterir:",
         "What does a typical day look like?",
         "What do you like most about working here?",
         "What are the next steps?",
         "", "Mülakatı olan arkadaşına gönder 📌"], 'wat', P_YURT), 'Mülakat: son soru')

reel((146, '2026-12-29', '20:30'), {
    'id': 'g31-nasil-darisi', 'template': 'nasil', 'hook': "‘Darısı başına’<br><em>nasıl denir?</em>", 'literal': 'Millet to your head!',
    'options': [{'en': "You're next!", 'tr': 'Nişanda, düğünde'},
                {'en': 'Hope you get one too!', 'tr': 'Bir şey alınınca'},
                {'en': 'Fingers crossed!', 'tr': 'Bekleyen birine'}],
    'cover': "‘Darısı başına’<br><em>nasıl denir?</em>"},
    cap(["“Darısı başına” İngilizcede “millet to your head” değil 😂 (darı = millet)",
         "Nişan, düğün, mezuniyet: You're next!",
         "Bir şey kazanılınca: Hope you get one too!",
         "Bekleyen birine: Fingers crossed! (Şansın açık olsun!)",
         "", "Kaydet 📌 2027'de kime “darısı başına” diyeceksin? 👇"], 'nasil'), 'Darısı başına')

reel(None, {
    'id': 'g32-nasil-ohsun', 'template': 'nasil', 'hook': "‘Oh olsun!’<br><em>nasıl denir?</em>", 'literal': 'Oh, let it be!',
    'options': [{'en': 'Serves you right!', 'tr': 'Oh olsun sana!'},
                {'en': 'You had it coming!', 'tr': 'Hak ettin!'},
                {'en': "That's karma!", 'tr': 'İşte karma!'}],
    'cover': "‘Oh olsun!’<br><em>nasıl denir?</em>"}, None, 'Oh olsun')

reel((148, '2026-12-31', '19:30'), {
    'id': 'g33-vs-2027', 'template': 'vs', 'badge': 'YENİ YIL 2027', 'hook': '2027<br><em>hedefleri</em>', 'tr_label': 'ESKİ USUL', 'na_label': 'GEN Z USULÜ',
    'rounds': [{'ctx': '‘Spora başlayacağım’', 'tr': 'I will go to the gym.', 'na': 'Gym arc starts now.'},
               {'ctx': '‘Çok çalışacağım’', 'tr': 'I will study more.', 'na': 'Locking in.'},
               {'ctx': '‘Ekranı azaltacağım’', 'tr': "I'll use my phone less.", 'na': 'Touching more grass.'}],
    'cover': '2027 hedefi<br><em>Gen Z usulü</em>'},
    cap(["Yeni yıl hedefini Gen Z usulü söyle 🎆 Mutlu yıllar, Happy New Year! 💜",
         "I will go to the gym. → Gym arc starts now. (arc = yeni dönem, gelişim hikâyesi)",
         "I will study more. → Locking in. (tam odak)",
         "I'll use my phone less. → Touching more grass. (ekrandan çık, dışarı çık)",
         "", "Senin 2027 hedefin ne? İngilizce yaz, Goof cevaplasın 👇"], 'yeniyil', P_GENEL), '2027 hedefi Gen Z usulü')


# ================= CAROUSEL =================

car((105, '2026-12-01', '12:30'), {
    'id': 'k01-wat-mulakat', 'kicker': 'WORK & TRAVEL 2027', 'hook': 'İşveren mülakatına<br><em>bu 5 soruyla</em> hazırlan',
    'promise': 'Her soruya kısa ve doğal bir cevap.',
    'items': items(('KENDİNİ ANLAT', 'Tell me about yourself.', 'Bize kendinden bahset.', 'R: I study tourism, and I love meeting people.'),
                   ('NEDEN BU İŞ?', 'Why do you want this job?', 'Bu işi neden istiyorsun?', 'R: I enjoy working in a busy, friendly team.'),
                   ('DENEYİM', 'Have you worked with customers?', 'Müşteriyle çalıştın mı?', 'R: Yes, I worked at a café last summer.'),
                   ('ZOR DURUM', 'What would you do if a guest got angry?', 'Bir misafir sinirlenirse ne yaparsın?', "R: I'd stay calm, listen and find a solution."),
                   ('TARİHLER', 'When are you available?', 'Hangi tarihlerde müsaitsin?', "R: I'm available from June 15 to September 20.")),
    'quiz': {'q': "‘Can you work weekends?’<br>En iyi cevap:", 'options': ['Yes, no problem!', "Maybe, I don't know.", "I'd rather not."], 'answer': 0,
             'why': 'Sezonluk işte esneklik önemli: net ve olumlu cevap ver.'},
    'save': 'Kaydet:<br><em>mülakattan önce bak.</em>', 'send': "Work & Travel'a başvuran arkadaşına gönder.",
    'ask': 'Mülakatın ne zaman? En çok hangi soru korkutuyor?'},
    cap(["Work & Travel 2027 için işveren mülakatın yaklaşıyorsa kaydet 📌",
         "Sorulabilecek 5 soru ve her birine kısa, doğal bir cevap: kendini anlat, neden bu iş, deneyim, zor müşteri, tarihler. Sonda mini test var.",
         "", "Başvuran arkadaşına gönder 💜"], 'wat', P_YURT), 'W&T işveren mülakatı')

car((108, '2026-12-03', '12:30'), {
    'id': 'k02-toplanti', 'kicker': 'ONLINE TOPLANTI', 'hook': "Zoom'da, Teams'te<br><em>bu 5 cümle</em> yeter",
    'promise': 'Online ders, staj ya da iş: kamera açıkken lazım.',
    'items': items(('MİKROFON', 'Sorry, I was on mute.', 'Pardon, mikrofonum kapalıydı.', "T: Karşındakine: <b>You're on mute.</b>"),
                   ('EKRAN', 'Can everyone see my screen?', 'Herkes ekranımı görebiliyor mu?', 'R: Yes, we can see it.'),
                   ('BAĞLANTI', 'You froze for a second.', 'Bir an donup kaldın.', "T: Ses gidip geliyorsa: <b>You're breaking up.</b>"),
                   ('LİNK', "I'll drop the link in the chat.", 'Linki sohbete bırakıyorum.', 'T: <b>drop</b> = hızlıca paylaşmak.'),
                   ('SONRAYA', "Let's take this offline.", 'Bunu toplantıdan sonra konuşalım.', 'T: İnterneti kapat demek değil!')),
    'quiz': {'q': "Hocan: ‘You're on mute.’<br>Ne yapmalısın?", 'options': ['Konuşmayı bırak.', 'Mikrofonunu aç.', 'Kamerayı kapat.'], 'answer': 1,
             'why': '<b>on mute</b> = mikrofon kapalı. Aç ve devam et.'},
    'save': 'Kaydet:<br><em>toplantıdan önce bak.</em>', 'send': 'Online staj yapan arkadaşına gönder.',
    'ask': 'Online toplantıda başına gelen en garip şey ne?'},
    cap(["Online derste, stajda, iş toplantısında: kamera açıkken lazım olan 5 İngilizce cümle 💻",
         "Sorry, I was on mute · Can everyone see my screen? · You froze · I'll drop the link in the chat · Let's take this offline",
         "", "Kaydet 📌 Online toplantıda başına gelen en garip şey ne? Yorumlara yaz 👇"], 'is', P_GENEL), 'Online toplantı')

car((111, '2026-12-05', '12:30'), {
    'id': 'k03-yilin-kelimeleri', 'kicker': 'YILIN KELİMELERİ 2026', 'hook': "Sözlükler seçti:<br><em>2026'nın</em> 5 kelimesi",
    'promise': 'Anlamları ve gerçek cümlelerde kullanımları.',
    'items': items(('CAMBRIDGE: HUMAN', 'This is human-made, not AI.', 'Bu insan yapımı, yapay zekâ değil.', "T: Cambridge'in 2026 kelimesi: <b>human-written</b>, <b>human-made</b>."),
                   ('COLLINS: MOGGING', 'Her new phone mogs mine.', 'Yeni telefonu benimkine fark atıyor.', "T: <b>mog</b> = gölgede bırakmak. Collins'in 2026 kelimesi."),
                   ('DICTIONARY.COM: MAXXING', "I'm sleepmaxxing this week.", 'Bu hafta uykumu sonuna kadar optimize ediyorum.', 'T: <b>-maxxing</b> = bir şeyi sonuna kadar artırmak.'),
                   ('KISA LİSTE: UNC', 'Okay unc, calm down.', 'Tamam amca, sakin ol.', "T: Dictionary.com kısa listesinde: 'eski kafalı' diye takılmak."),
                   ('İZLENECEK: FOBO', 'AI is giving me FOBO.', 'Yapay zekâ bende FOBO yapıyor.', 'T: <b>fear of becoming obsolete</b> = gereksiz kalma korkusu.')),
    'quiz': {'q': "‘The sequel mogs the original.’", 'options': ['Devam filmi ilkini gölgede bırakıyor.', 'Devam filmi ilkini kopyalıyor.', 'Devam filmi ilkinden kötü.'], 'answer': 0,
             'why': '<b>mog</b> = fark atmak, gölgede bırakmak.'},
    'save': "Kaydet:<br><em>2026'yı 5 kelimede anla.</em>", 'send': 'Kelime meraklısı arkadaşına gönder.',
    'ask': "Sence 2026'nın kelimesi ne olmalıydı?"},
    cap(["Sözlükler 2026'nın kelimelerini seçti 🏆",
         "Cambridge: human · Collins: mogging · Dictionary.com: maxxing (kısa listede unc da vardı) · Cambridge'in izlenecek kelimesi: FOBO",
         "Her birinin anlamı ve gerçek cümlede kullanımı karuselde; sonda mini test var.",
         "", "Sence 2026'nın kelimesi ne olmalıydı? 👇"], 'guncel'), "2026'nın kelimeleri")

car((115, '2026-12-08', '12:30'), {
    'id': 'k04-mesaj', 'kicker': 'MESAJLAŞMA', 'hook': 'Yabancı arkadaşın<br><em>böyle yazarsa</em>',
    'promise': '5 kısaltma: ne demek, nasıl cevap verilir.',
    'items': items(('NGL', 'ngl, that movie was mid.', 'Yalan yok, o film vasattı.', 'T: <b>ngl</b> = not gonna lie. <b>mid</b> = vasat.'),
                   ('WYD', 'wyd?', 'Napıyosun?', 'R: nm, just chilling. hbu?'),
                   ('LMK', 'lmk if you can come!', 'Gelebilirsen haber ver!', 'T: <b>lmk</b> = let me know.'),
                   ('OMW', 'omw, 5 mins!', 'Yoldayım, 5 dakikaya oradayım!', 'T: <b>omw</b> = on my way. Bazen daha evden çıkmamıştır.'),
                   ('FR', 'fr? no way!', 'Ciddi misin? Olamaz!', 'T: <b>fr</b> = for real. Güçlü onay: <b>fr fr</b>.')),
    'quiz': {'q': "‘hbu?’ ne demek?", 'options': ['Hepimiz mi?', 'Ya sen?', 'Merhaba dostum!'], 'answer': 1,
             'why': '<b>hbu</b> = how about you, yani “ya sen?”'},
    'save': 'Kaydet:<br><em>mesajlarda çözersin.</em>', 'send': 'Yabancı arkadaşıyla yazışan birine gönder.',
    'ask': 'En çok hangi kısaltmayı görüyorsun?'},
    cap(["Yabancı arkadaşın “ngl”, “wyd”, “lmk” yazdı ve sen dondun mu? 📱",
         "ngl = not gonna lie · wyd = what (are) you doing · lmk = let me know · omw = on my way · fr = for real",
         "Hepsi örnek mesaj ve cevabıyla karuselde.",
         "", "Kaydet 📌 Sen en çok hangisini görüyorsun? 👇"], 'guncel'), 'Mesajlaşma kısaltmaları')

car((118, '2026-12-10', '12:30'), {
    'id': 'k05-vize', 'kicker': 'VİZE GÖRÜŞMESİ', 'hook': 'Vize görüşmesinde<br><em>kısa ve net</em> konuş',
    'promise': 'Sorulabilecek 5 soru, tek cümlelik cevaplar.',
    'items': items(('AMAÇ', "What's the purpose of your trip?", 'Seyahatinin amacı ne?', "R: I'm joining the Work and Travel program."),
                   ('İŞ', 'Where will you work?', 'Nerede çalışacaksın?', 'R: At a water park in Virginia, as a lifeguard.'),
                   ('OKUL', 'What do you study?', 'Ne okuyorsun?', "R: I'm a third-year engineering student."),
                   ('DÖNÜŞ', 'When will you come back?', 'Ne zaman döneceksin?', 'R: In September, before my semester starts.'),
                   ('SONRASI', 'What will you do after graduation?', 'Mezun olunca ne yapacaksın?', 'R: I plan to work as an engineer in Türkiye.')),
    'quiz': {'q': "‘Have you been to the US before?’<br>İlk kez gidiyorsun:", 'options': ['No, this is my first time.', 'No, never in my life.', 'Not yet, I am going.'], 'answer': 0,
             'why': 'Kısa ve doğal: <b>No, this is my first time.</b>'},
    'save': 'Kaydet:<br><em>görüşmeden önce bak.</em>', 'send': 'Vize randevusu olan arkadaşına gönder.',
    'ask': 'Vize görüşmesinde en çok hangi soru seni geriyor?'},
    cap(["Work & Travel vize görüşmesine hazırlanıyorsan kaydet 📌",
         "Sorulabilecek 5 soru ve tek cümlelik net cevaplar: amaç, iş yeri, okul, dönüş tarihi, mezuniyet sonrası.",
         "İpucu: Ezber paragraf değil, kısa ve doğal cümleler.",
         "", "Randevusu yaklaşan arkadaşına gönder 💜"], 'wat', P_YURT), 'W&T vize görüşmesi')

car((121, '2026-12-12', '12:30'), {
    'id': 'k06-genz', 'kicker': 'GEN Z İNGİLİZCESİ', 'hook': "Dizide, TikTok'ta<br><em>her gün duyduğun</em> 5 kelime",
    'promise': 'Anlamı, örnek cümle ve ne zaman kullanılmaz.',
    'items': items(('LOCKED IN', "Finals week. I'm locked in.", 'Final haftası. Tam odaklandım.', 'T: Arkadaş arasında; mülakatta değil.'),
                   ('DELULU', "I'm delulu, but it's working.", 'Hayalciyim ama işe yarıyor.', "T: <b>delusional</b>'dan: kendini tatlı tatlı kandırmak."),
                   ('CANON EVENT', 'Missing the last bus is a canon event.', 'Son otobüsü kaçırmak herkesin başına gelir.', "T: Herkesin yaşadığı, 'olması gereken' an."),
                   ('SIDE QUEST', 'Coffee first. Quick side quest.', 'Önce kahve. Küçük bir yan görev.', 'T: Oyunlardan: plan dışı küçük macera.'),
                   ('AURA', 'He walked in with so much aura.', 'İçeri öyle bir havayla girdi ki.', 'T: <b>aura farming</b> = havalı görünmeye çalışmak.')),
    'quiz': {'q': "‘Finals week. I'm locked in.’", 'options': ['Odama kilitlendim.', 'Tam odaklandım.', 'Sınavdan kaçtım.'], 'answer': 1,
             'why': '<b>locked in</b> = dikkatini tamamen vermiş, odaklanmış.'},
    'save': 'Kaydet:<br><em>dizide yakala.</em>', 'send': "Hep TikTok izleyen arkadaşına gönder.",
    'ask': 'Bu hafta hangisi sendin?'},
    cap(["Dizide, TikTok'ta, yabancı arkadaşlarının mesajlarında her gün duyduğun 5 Gen Z kelimesi 📱",
         "locked in · delulu · canon event · side quest · aura",
         "Anlamları ve örnek cümleler karuselde. Küçük uyarı: Bunlar arkadaş arası; mülakatta kullanma 😄",
         "", "Bu hafta hangisi sendin? 👇"], 'guncel'), 'Gen Z İngilizcesi')

car((125, '2026-12-15', '12:30'), {
    'id': 'k07-eposta', 'kicker': 'E-POSTA DİLİ', 'hook': 'İş e-postasında<br><em>aslında ne diyorlar?</em>',
    'promise': 'Kibar kalıplar ve arkasındaki gerçek anlam.',
    'items': items(('PER MY LAST EMAIL', 'Per my last email…', 'Son e-postamda da yazdığım gibi…', "T: Çoğu zaman: <b>'Zaten yazmıştım.'</b>"),
                   ('JUST FOLLOWING UP', 'Just following up on this.', 'Bu konuyu takip ediyorum.', "T: Çoğu zaman: <b>'Hâlâ cevap bekliyorum.'</b>"),
                   ('THANKS IN ADVANCE', 'Thanks in advance!', 'Şimdiden teşekkürler!', "T: Kibar ama: <b>'Yapacağını varsayıyorum.'</b>"),
                   ('GENTLE REMINDER', 'Just a gentle reminder…', 'Nazik bir hatırlatma…', "T: Çoğu zaman: <b>'Unuttun, değil mi?'</b>"),
                   ('LET ME KNOW', 'Let me know if you have any questions.', 'Sorun olursa haber ver.', 'T: Bu gerçekten kibar ve güvenli. Kullan!')),
    'quiz': {'q': "Müdürün: ‘Per my last email…’<br>En iyi cevap:", 'options': ['Thanks for the reminder!', "So sorry, I'll do it today.", 'What last email?'], 'answer': 1,
             'why': 'Kısa bir özür ve net bir zaman ver.'},
    'save': 'Kaydet:<br><em>e-postayı doğru oku.</em>', 'send': 'Stajda İngilizce yazışan arkadaşına gönder.',
    'ask': 'Sen hangisini en çok görüyorsun?'},
    cap(["İş e-postasındaki kibar kalıpların arkasında bambaşka mesajlar var 📧",
         "Per my last email = “Zaten yazmıştım” · Just following up = “Hâlâ cevap yok” · Just a gentle reminder = “Unuttun, değil mi?”",
         "Hepsi ve doğru cevap verme şekli karuselde.",
         "", "Kaydet 📌 İşte ya da okulda en çok hangisini görüyorsun? 👇"], 'is'), 'E-posta dili')

car((128, '2026-12-17', '12:30'), {
    'id': 'k08-ofis-fiil', 'kicker': 'OFİS İNGİLİZCESİ', 'hook': 'Ofiste her gün<br><em>bu 5 fiili</em> duyacaksın',
    'promise': "E-postada, toplantıda, Slack'te.",
    'items': items(('REACH OUT', 'Feel free to reach out.', 'Çekinmeden ulaş.', 'T: <b>reach out</b> = iletişime geçmek.'),
                   ('FOLLOW UP', "I'll follow up next week.", 'Haftaya tekrar yazarım.', 'T: Bir konuyu takip etmek, tekrar dönmek.'),
                   ('LOOP IN', "I'll loop in Ayşe.", "Ayşe'yi de dahil ediyorum.", 'T: Birini e-postaya ya da konuya eklemek.'),
                   ('CIRCLE BACK', "Let's circle back to this.", 'Buna sonra dönelim.', 'T: Bir konuya daha sonra geri dönmek.'),
                   ('SIGN OFF ON', 'Can you sign off on this?', 'Bunu onaylar mısın?', 'T: <b>sign off on</b> = resmî olarak onaylamak.')),
    'quiz': {'q': "‘I'll loop you in.’", 'options': ['Seni de dahil edeceğim.', 'Seni döngüye sokacağım.', 'Seni engelleyeceğim.'], 'answer': 0,
             'why': '<b>loop in</b> = birini konuya, e-postaya eklemek.'},
    'save': 'Kaydet:<br><em>stajın ilk günü lazım.</em>', 'send': 'Staja başlayacak arkadaşına gönder.',
    'ask': 'Hangisini Türkçe konuşurken de kullanıyorsun?'},
    cap(["Ofiste, e-postada, Slack'te her gün duyacağın 5 phrasal verb 💼",
         "reach out · follow up · loop in · circle back · sign off on",
         "Hepsi örnek cümle ve Türkçesiyle; sonda mini test.",
         "", "Kaydet 📌 Bunları Türkçe cümleye karıştıran plaza arkadaşını etiketle 😄"], 'is', P_GENEL), 'Ofis fiilleri')

car((131, '2026-12-19', '12:30'), {
    'id': 'k09-erasmus-sozlu', 'kicker': 'ERASMUS 2027–28', 'hook': 'Erasmus sözlü sınavına<br><em>bu 5 soruyla</em> hazırlan',
    'promise': 'Sorulabilecek sorular ve doğal cevap kalıpları.',
    'items': items(('NEDEN ERASMUS?', 'Why do you want to go on Erasmus?', "Neden Erasmus'a gitmek istiyorsun?", 'R: I want to study in an international environment.'),
                   ('NEDEN ORASI?', 'Why did you choose this university?', 'Neden bu üniversiteyi seçtin?', "R: It's strong in my field, and the courses fit mine."),
                   ('KATKISI', 'How will it help your studies?', 'Derslerine nasıl katkı sağlar?', "R: I'll take courses we don't have at home."),
                   ('ZORLUKLAR', 'How will you deal with problems abroad?', 'Yurt dışında sorunlarla nasıl başa çıkarsın?', "R: I'm independent, and I ask for help when I need it."),
                   ('KENDİNİ TANIT', 'Tell us about yourself.', 'Kendinden bahset.', "R: I'm a second-year architecture student from Bursa.")),
    'quiz': {'q': 'Soruyu anlamadın:', 'options': ['What?', 'Could you repeat the question, please?', "I don't understand English."], 'answer': 1,
             'why': 'Soruyu tekrar istemek tamamen normal: kibar ve güvenli.'},
    'save': 'Kaydet:<br><em>sınavdan önce bak.</em>', 'send': "Erasmus'a başvuracak arkadaşına gönder.",
    'ask': 'Erasmus için hangi ülkeyi düşünüyorsun?'},
    cap(["Erasmus 2027–28 başvuru dönemi birçok üniversitede yaklaşıyor; dil sınavının sözlü kısmına hazırlanıyorsan kaydet 📌",
         "Sorulabilecek 5 soru ve doğal cevap kalıpları: neden Erasmus, neden o üniversite, katkısı, zorluklar, kendini tanıtma.",
         "Tarihleri kendi üniversitenin Erasmus ofisinden kontrol et.",
         "", "Başvuracak arkadaşına gönder 💜"], 'erasmus', P_YURT), 'Erasmus sözlü sınav')

car((135, '2026-12-22', '12:30'), {
    'id': 'k10-sosyal', 'kicker': 'SOSYAL MEDYA', 'hook': "‘SS at’ İngilizcede<br><em>nasıl denir?</em>",
    'promise': 'Her gün dediğimiz 5 şeyin doğal İngilizcesi.',
    'items': items(('SS AT', 'Can you send me a screenshot?', 'SS atar mısın?', 'T: Kısaca: <b>Screenshot it!</b> <b>SS</b> bizdeki kadar yaygın değil.'),
                   ('KONUM AT', 'Drop me a pin!', 'Konum at!', 'T: Ya da: <b>Send me your location.</b>'),
                   ('SES AT', "I'll send you a voice note.", 'Sana ses atarım.', 'T: <b>throw</b> değil, <b>send</b>!'),
                   ('STORY AT', 'Post it on your story!', "Story'ne at!", 'T: Story için <b>on</b>: <b>on your story</b>.'),
                   ('GT', 'Can you follow me back?', 'Geri takip eder misin?', 'T: Takipleşmek: <b>follow each other</b>.')),
    'quiz': {'q': "‘Konum at!’", 'options': ['Throw me a location!', 'Drop me a pin!', 'Give me a place!'], 'answer': 1,
             'why': '<b>Drop a pin</b> = haritadan konumunu gönder.'},
    'save': "Kaydet:<br><em>DM'de lazım.</em>", 'send': 'Yabancı arkadaşına DM atan birine gönder.',
    'ask': 'Başka hangisinin İngilizcesini merak ediyorsun?'},
    cap(["“SS at”, “konum at”, “ses at”... Her gün dediğimiz bu cümlelerin İngilizcesi 📱",
         "Send me a screenshot · Drop me a pin · I'll send you a voice note · Post it on your story · Follow me back",
         "Not: SS kısaltması İngilizcede bizdeki kadar yaygın değil; screenshot de geç.",
         "", "Kaydet 📌 Başka hangisini merak ediyorsun? 👇"], 'guncel'), 'Sosyal medya İngilizcesi')

car((138, '2026-12-24', '12:30'), {
    'id': 'k11-kibar-hayir', 'kicker': 'KİBAR HAYIR', 'hook': "‘No’ demeden<br><em>hayır demenin</em> 5 yolu",
    'promise': "Native'ler çoğu zaman 'no' yerine bunları der.",
    'items': items(("I'M GOOD", "I'm good, thanks!", 'Gerek yok, sağ ol!', 'T: Teklife hayır. İstiyorsan: <b>Yes, please!</b>'),
                   ("I'LL PASS", "I think I'll pass this time.", 'Bu sefer pas geçeyim.', 'T: Daveti kibarca reddetmek için.'),
                   ('RAIN CHECK', 'Can I take a rain check?', 'Başka zamana erteleyebilir miyiz?', 'T: Reddetmiyorsun, erteliyorsun.'),
                   ('MAYBE NEXT TIME', 'Maybe next time!', 'Belki bir dahaki sefere!', 'T: Sıcak ve güvenli bir hayır.'),
                   ("I'LL THINK ABOUT IT", "I'll think about it.", 'Bir düşüneyim.', 'T: Çoğu zaman yumuşak bir hayır.')),
    'quiz': {'q': 'Partiye çağrıldın, gelemiyorsun.<br>En kibarı:', 'options': ['No.', "I can't, but can I take a rain check?", 'Nope, not interested.'], 'answer': 1,
             'why': 'Reddederken başka bir zaman önermek sıcak duyulur.'},
    'save': 'Kaydet:<br><em>kibar kal.</em>', 'send': "Hep 'no' diyen arkadaşına gönder.",
    'ask': 'Sen en çok hangisini kullanırsın?'},
    cap(["İngilizcede düz bir “No” bazen sert durur. Native'ler çoğu zaman bunları der 🙅",
         "I'm good, thanks! · I'll pass this time · Can I take a rain check? · Maybe next time! · I'll think about it",
         "Dikkat: “I'm good” bir teklife hayır demek; kahve istiyorsan söyleme 😄",
         "", "Kaydet 📌 Yılbaşı davetlerinde lazım olacak. Sen hangisini kullanırsın? 👇"], 'konusma'), 'Kibar hayır')

car((141, '2026-12-26', '12:30'), {
    'id': 'k12-yeniyil-mesaj', 'kicker': 'YENİ YIL MESAJI', 'hook': 'Yeni yıl mesajını<br><em>doğru tonda</em> yaz',
    'promise': 'Grup sohbeti, arkadaş, hoca, iş yeri, LinkedIn.',
    'items': items(('GRUP SOHBETİ', 'HNY!! 2027 is our year fr', 'Mutlu yıllar!! 2027 bizim yılımız, cidden', 'T: <b>HNY</b> = Happy New Year. Sadece samimi ortamda.'),
                   ('ARKADAŞA', "Here's to more trips together!", 'Birlikte daha çok geziye!', "T: <b>Here's to…</b> = …a kadeh kaldırıyorum."),
                   ('HOCANA', 'Thank you for all your support this year.', 'Bu yılki desteğiniz için teşekkürler.', 'R: Happy New Year to you too!'),
                   ('İŞ YERİNE', 'Wishing you a happy and healthy 2027!', 'Mutlu ve sağlıklı bir 2027 dilerim!', 'T: Herkese uyar: resmî ama sıcak.'),
                   ('LINKEDIN', 'Grateful for everything I learned in 2026.', "2026'da öğrendiğim her şey için minnettarım.", 'T: Kısa ve samimi tut.')),
    'quiz': {'q': 'Hocana yazıyorsun:', 'options': ['HNY!! love u', 'Wishing you a happy and healthy 2027!', 'New year, new me lol'], 'answer': 1,
             'why': 'Hocaya: sıcak ama resmî. Kısaltma yok.'},
    'save': "Kaydet:<br><em>31 Aralık'ta lazım.</em>", 'send': 'Yabancı arkadaşına mesaj atacak birine gönder.',
    'ask': 'Bu yıl kime İngilizce mesaj atacaksın?'},
    cap(["Yeni yıl mesajını İngilizce ve doğru tonda yaz 🎆",
         "Grup sohbeti: HNY!! 2027 is our year fr · Arkadaş: Here's to more trips together! · Hoca: Thank you for all your support this year. · İş yeri: Wishing you a happy and healthy 2027!",
         "", "Kaydet 📌 31 Aralık'ta lazım olacak. Kime yazacaksın? 👇"], 'yeniyil'), 'Yeni yıl mesajı')

car((145, '2026-12-29', '12:30'), {
    'id': 'k13-hedef', 'kicker': '2027 HEDEFLERİ', 'hook': '2027 hedefini<br><em>İngilizce</em> söyle',
    'promise': '5 kalıp, kendi hedefinle doldur.',
    'items': items(('KARAR', "In 2027, I'm going to lock in.", "2027'de tam odaklanacağım.", "T: Kararlı plan: <b>I'm going to…</b>"),
                   ('BAŞLAMAK', 'I want to start speaking more English.', 'Daha çok İngilizce konuşmaya başlamak istiyorum.', 'T: <b>start</b> + <b>-ing</b>.'),
                   ('AZALTMAK', "I'm cutting down on doomscrolling.", 'Sonsuz kaydırmayı azaltıyorum.', 'T: <b>cut down on</b> = azaltmak.'),
                   ('HEDEF', 'My goal is to get a 7 in IELTS.', "Hedefim IELTS'ten 7 almak.", "R: You've got this!"),
                   ('YENİ DÖNEM', 'This is my glow-up year.', 'Bu benim parlama yılım.', 'T: <b>glow-up</b> = kendini geliştirip parlamak.')),
    'quiz': {'q': "‘I'm cutting down on sugar.’", 'options': ['Şekeri tamamen bırakıyorum.', 'Şekeri azaltıyorum.', 'Şekeri kesiyorum.'], 'answer': 1,
             'why': '<b>cut down on</b> = azaltmak. Tamamen bırakmak: <b>quit</b>.'},
    'save': 'Kaydet:<br><em>yıl boyu bak.</em>', 'send': 'Hedefini birlikte takip edeceğin arkadaşına gönder.',
    'ask': '2027 hedefini İngilizce yaz!'},
    cap(["2027 hedefini İngilizce söyle 🎯 5 kalıp, kendi hedefinle doldur:",
         "I'm going to lock in · I want to start… · I'm cutting down on… · My goal is to… · This is my glow-up year",
         "", "Yorumlara 2027 hedefini İngilizce yaz, Goof cevaplasın 👇"], 'yeniyil', P_GENEL), '2027 hedefleri')

car((147, '2026-12-31', '12:30'), {
    'id': 'k14-aralik-ozet', 'kicker': 'ARALIK ÖZETİ', 'hook': 'Bu ay öğrendiğin<br><em>5 altın cümle</em>',
    'promise': "2027'ye bunlarla gir.",
    'items': items(('DAVET', "I'm down! What time?", 'Varım! Saat kaçta?', "T: <b>Who's down?</b> = Kim var?"),
                   ('TOPLANTI', 'Sorry, I was on mute.', 'Pardon, mikrofonum kapalıydı.', 'T: <b>on mute</b>, dilsiz değil!'),
                   ('İŞ', "I'll get back to you.", 'Sana dönüş yaparım.', 'T: <b>return you</b> değil.'),
                   ('NAZAR', 'Knock on wood!', 'Nazar değmesin!', "T: İngiltere'de: <b>Touch wood!</b>"),
                   ('TEKLİF', "I'm good, thanks!", 'Gerek yok, sağ ol!', 'T: Bir teklife kibar hayır.')),
    'quiz': {'q': "‘Who's down for pizza?’", 'options': ['Aşağıda kim var?', 'Pizzaya kim var?', 'Pizza kimde?'], 'answer': 1,
             'why': "<b>Who's down?</b> = Kim katılıyor? Cevap: <b>I'm down!</b>"},
    'save': "Kaydet:<br><em>2027'ye hazır ol.</em>", 'send': 'Birlikte İngilizce çalıştığın arkadaşına gönder.',
    'ask': "2027'de İngilizceyle ne yapmak istiyorsun?"},
    cap(["Aralık'ta öğrendiğin 5 altın cümle, tek yerde 🏆 Mutlu yıllar!",
         "I'm down! · Sorry, I was on mute · I'll get back to you · Knock on wood! · I'm good, thanks!",
         "", "Kaydet 📌 2027'de İngilizceyle ne yapmak istiyorsun? Yorumlara yaz 💜"], 'yeniyil', P_GENEL), 'Aralık özeti')

car(None, {
    'id': 'k15-wat-iste', 'kicker': 'WORK & TRAVEL · İŞTE', 'hook': 'İşin ilk haftası:<br><em>bu 5 cümle</em> lazım',
    'promise': 'Eğitim, mola, vardiya ve yardım istemek.',
    'items': items(('EĞİTİM', 'Could you show me how this works?', 'Bunun nasıl çalıştığını gösterir misin?', 'R: Sure, watch me first.'),
                   ('ANLAMADIN', "Sorry, I didn't catch that.", 'Pardon, tam anlayamadım.', 'T: <b>What?</b> yerine bu: kibar ve doğal.'),
                   ('MOLA', 'Is it okay if I take my break now?', 'Şimdi molamı alabilir miyim?', 'R: Sure, fifteen minutes.'),
                   ('VARDİYA', 'Could I swap shifts with someone?', 'Biriyle vardiya değiştirebilir miyim?', 'T: <b>swap shifts</b> = vardiya değişmek.'),
                   ('MÜŞTERİ', 'Let me check that for you.', 'Hemen bakıyorum.', 'T: Cevabı bilmiyorsan en güvenli cümle.')),
    'quiz': {'q': 'Müdürün çok hızlı konuştu,<br>anlamadın:', 'options': ['What?', "Sorry, I didn't catch that.", 'Repeat!'], 'answer': 1,
             'why': '<b>What?</b> ve <b>Repeat!</b> sert duyulur.'},
    'save': 'Kaydet:<br><em>ilk hafta lazım.</em>', 'send': "Work & Travel'a gidecek arkadaşına gönder.",
    'ask': 'Hangi işte çalışmak istiyorsun?'}, None, 'W&T işte ilk hafta')


def main():
    ig = {p['n']: p for p in json.loads(IG_POSTS.read_text(encoding='utf-8'))} if IG_POSTS.exists() else {}
    plan, posts = [], []
    for r in R:
        it = dict(r['item'], kind='reels')
        plan.append(it)
        if r['slot'] is None:
            continue
        n_old, d, t = r['slot']
        old = ig.get(n_old, {})
        assert not old or (old['date'], old['time']) == (d, t), (n_old, old.get('date'), old.get('time'), d, t)
        posts.append({'id': it['id'], 'replaces': n_old, 'date': d, 'time': t, 'kind': 'reels', 'trial': old.get('trial'),
                      'title': r['title'], 'caption': r['caption']})
    for c in C:
        it = dict(c['item'], kind='carousel')
        plan.append(it)
        if c['slot'] is None:
            continue
        n_old, d, t = c['slot']
        old = ig.get(n_old, {})
        assert not old or (old['date'], old['time']) == (d, t), (n_old, old.get('date'), old.get('time'), d, t)
        alts = ([f"Kapak: {plain(it['hook'])}"] + [f"{x['en']} ({x['tr']})" for x in it['items']]
                + [f"Mini test: {plain(it['quiz']['q'])}", f"Cevap: {it['quiz']['options'][it['quiz']['answer']]}"]
                + ['Özet: ' + ' · '.join(x['en'] for x in it['items']), 'Kaydet, gönder, yorum yap'])
        posts.append({'id': it['id'], 'replaces': n_old, 'date': d, 'time': t, 'kind': 'carousel', 'trial': None,
                      'title': c['title'], 'caption': c['caption'], 'alt_texts': alts})
    (HERE / 'guncel.json').write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding='utf-8')
    (HERE / 'guncel_posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1), encoding='utf-8')
    slots = [(p['date'], p['time']) for p in posts]
    assert len(slots) == len(set(slots)), 'aynı slota iki gönderi'
    ids = [x['id'] for x in plan]
    assert len(ids) == len(set(ids)), 'aynı id iki kez'
    for p in posts:
        tags = re.findall(r'#\w*[^\W\d_]\w*', p['caption'])
        assert len(tags) <= 5, (p['id'], tags)
        assert len(p['caption']) <= 2200, p['id']
    # açıklamalar en çok 12 kelime (kalite kuralı)
    for x in plan:
        for k in ('explain',):
            if x.get(k):
                w = len(plain(x[k]).split())
                assert w <= 12, (x['id'], w, plain(x[k]))
    print(len(R), 'reels,', len(C), 'carousel ·', len(posts), 'Instagram gönderisi')


if __name__ == '__main__':
    main()
