#!/usr/bin/env python3
"""Her gün en az bir deneme (trial) Reels: 30 Kasım – 31 Aralık 2026.

Salı, perşembe ve cumartesi 20:30'da zaten deneme Reels var (plans/guncel.py). Bu plan pazartesi, çarşamba, cuma,
pazar ve 30–31 Aralık'a 20:30'da birer deneme ekler: 19 yeni video. Deneme Reels önce takip etmeyenlere gösterilir;
iyi giderse (SS_PERFORMANCE) Instagram kendiliğinden takipçilere de açar.

Denemeler bilerek farklı biçimleri dener: Türkçeden gelen modern hata (hata), "nasıl denir" (nasil), anlam testi (quiz),
uygulama sahnesi (urun) ve POV. Hangisinin takip etmeyenlerde tuttuğu insights.md'de "deneme" sütunuyla görülür.
Kurallar: ../ICERIK_STANDARDI.md (klasik örnek yok; açıklamalar en fazla 12 kelime).

Çıktılar: plans/deneme.json (render.py girdisi) ve plans/deneme_posts.json (Instagram gönderileri; integrate.py).
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TIME = '20:30'
TAGS = {
    'guncel': '#güncelingilizce #ingilizcekelime #ingilizceöğren #lingoof',
    'nasil': '#ingilizcenasıldenir #günlükingilizce #ingilizceöğren #lingoof',
    'konusma': '#ingilizcekonuşma #günlükingilizce #ingilizceöğren #lingoof',
    'is': '#işingilizcesi #ingilizceöğren #ingilizcekonuşma #lingoof',
    'wat': '#workandtravel #ingilizcemülakat #ingilizceöğren #lingoof',
    'erasmus': '#erasmus #yurtdışındaeğitim #ingilizcekonuşma #lingoof',
    'yurtdisi': '#yurtdışı #erasmus #ingilizcekonuşma #lingoof',
    'yeniyil': '#yeniyıl #ingilizceöğren #günlükingilizce #lingoof',
    'urun': '#ingilizceöğren #ingilizceuygulama #günlükingilizce #lingoof',
}
OK = "<b style='color:var(--ok-l)'>{}</b>"
FEAT = ['Her hata Türkçe açıklanır', "Goof'la sesli prova", 'Work & Travel yolu']


def plain(s):
    return re.sub(r'<[^>]+>', '', s).strip()


def cap(lines, tags):
    return '\n'.join(lines).strip() + '\n\n' + TAGS[tags]


R = []


def reel(date, item, caption, title):
    R.append({'date': date, 'item': item, 'caption': caption, 'title': title})


reel('2026-11-30', {
    'id': 'd01-hata-thankgod', 'template': 'hata', 'hook': 'Final sonucu geldi:<br><em>1 hata</em> var.',
    'wrong': 'Thanks God, I passed!', 'fix': 'Thank God, I passed!',
    'explain': 'Çok şükür: <b>Thank God</b>. <b>Thanks God</b> değil!',
    'cover': "‘Thanks God’<br><em>doğru mu?</em>"},
    cap(["“Çok şükür, geçtim!” derken “Thanks God” yazma 🙅",
         "Doğrusu: Thank God, I passed! (s yok)",
         "Thanks = teşekkürler; Thank God = çok şükür, neyse ki.",
         "", "Bu dönem hangi dersten “Thank God” diye çıktın? 😅👇"], 'konusma'), 'Thank God (deneme)')

reel('2026-12-02', {
    'id': 'd02-nasil-hosbulduk', 'template': 'nasil', 'hook': "‘Hoş bulduk’<br><em>nasıl denir?</em>", 'literal': 'We found it nice!',
    'options': [{'en': 'Good to be back!', 'tr': 'Dönünce'},
                {'en': 'Good to see you!', 'tr': 'Karşılanınca'},
                {'en': 'Great to be here!', 'tr': 'İlk kez gelince'}],
    'cover': "‘Hoş bulduk’<br><em>nasıl denir?</em>"},
    cap(["“Hoş geldin!” dediler; sıra “Hoş bulduk”ta ama İngilizcede birebir karşılığı yok 😅 “We found it nice!” değil.",
         "Dönünce: Good to be back!",
         "Karşılanınca: Thanks, good to see you!",
         "İlk kez gelince: Great to be here!",
         "", "Kaydet 📌 “İngilizcesi yok” dediğin başka hangi ifade var? 👇"], 'nasil'), 'Hoş bulduk (deneme)')

reel('2026-12-04', {
    'id': 'd03-quiz-rizz', 'template': 'quiz', 'hook': "‘He's got rizz’<br><em>ne demek?</em>",
    'options': ['Karizması var.', 'Pirinci var.'], 'answer': 0,
    'explain': "<b>rizz</b> = karizma, etkileme yeteneği. <b>charisma</b>'dan geliyor.",
    'cover': "‘Rizz’<br><em>ne demek?</em>"},
    cap(["“He's got rizz” pirinçle ilgili değil 🍚😄",
         "rizz = karizma, özellikle flörtte insanı etkileme yeteneği. “charisma”dan kısaltıldı; Oxford 2023'te yılın kelimesi seçmişti.",
         "He has no rizz. = Hiç karizması yok.",
         "", "Arkadaş grubunda en çok rizz'i olan kim? Etiketle 👇"], 'guncel'), 'rizz (deneme)')

reel('2026-12-06', {
    'id': 'd04-urun-order', 'template': 'urun', 'hook': 'Barista sensin.<br><em>Goof baksın.</em>',
    'sentence': "Can I get a name <span class='blank'></span> the order?", 'options': ['for', 'to', 'at'], 'pick': 1, 'right': 0,
    'fix': 'Can I get a name ' + OK.format('for') + ' the order?',
    'explain': 'Barista sorusu: <b>a name for the order</b>.', 'scene': 'scene_daily', 'features': FEAT,
    'cover': 'Barista<br><em>sorusu</em>'},
    cap(["Work & Travel'da kafede çalışıyorsan bu soruyu günde yüz kez soracaksın ☕",
         "“Can I get a name for the order?” = Sipariş için isminizi alabilir miyim?",
         "Müşteri olarak cevap: “Sure, it's Ece!”",
         "", "LINGOOF'ta yanlış şıkkı seçince Goof nedenini Türkçe açıklıyor; Work & Travel ve iş görüşmesi yolları da var. "
         "İlk dersler ücretsiz, link profilde 📲"], 'urun'), 'Uygulamada: name for the order (deneme)')

reel('2026-12-07', {
    'id': 'd05-pov-professor', 'template': 'pov', 'hook': "POV: Erasmus'ta<br><em>hocana cevap</em>",
    'them_name': 'PROF. MILLER · E-POSTA', 'them_avatar': 'char_role_b', 'them': 'Office hours are Tuesday at 2.',
    'wrong_tag': 'HOCAM ÇEVİRİSİ', 'wrong': 'Okay teacher, thank you!', 'right_tag': 'DOĞAL CEVAP', 'right': 'Thanks, Professor Miller!',
    'explain': 'Hocaya <b>teacher</b> denmez: <b>Professor</b> + soyadı.',
    'cover': "‘Hocam’<br><em>teacher mı?</em>"},
    cap(["Bizdeki “hocam” İngilizcede “teacher” olmuyor 🙅 Üniversitede hocaya “teacher” diye seslenilmez.",
         "Doğrusu: Thanks, Professor Miller! (Unvanı bilmiyorsan: Dr Miller)",
         "Bonus: office hours = hocanın öğrencilere ayırdığı soru saatleri.",
         "", "Erasmus'a gidecek arkadaşına gönder 📌"], 'erasmus'), 'Hocam ≠ teacher (deneme)')

reel('2026-12-09', {
    'id': 'd06-hata-spicy', 'template': 'hata', 'hook': 'Kebapçıda<br><em>1 hata</em> var.',
    'wrong': 'Wow, this kebab is so bitter!', 'fix': 'Wow, this kebab is so spicy!',
    'explain': 'Biber acısı: <b>spicy</b>. <b>bitter</b> = kahve, ilaç acısı.', 'goof_size': 360,
    'cover': "‘Acı’<br><em>bitter mı?</em>"},
    cap(["Türkçede “acı” iki ayrı şey, İngilizcede iki ayrı kelime 🌶️☕",
         "Biber acısı: spicy (ya da hot) → “This kebab is so spicy!”",
         "Kahve, ilaç acısı: bitter → “This coffee is bitter.”",
         "Yabancı arkadaşına kebap ısmarlarken: “Careful, it's spicy!”",
         "", "Sen acıya dayanıklı mısın? 😄👇"], 'konusma'), 'Acı: spicy / bitter (deneme)')

reel('2026-12-11', {
    'id': 'd07-nasil-hayirdir', 'template': 'nasil', 'hook': "‘Hayırdır?’<br><em>nasıl denir?</em>", 'literal': 'Is it charity?',
    'options': [{'en': "What's up?", 'tr': 'Bir şey mi oldu?'},
                {'en': 'Is everything okay?', 'tr': 'Her şey yolunda mı?'},
                {'en': "What's going on?", 'tr': 'Neler oluyor?'}],
    'cover': "‘Hayırdır?’<br><em>nasıl denir?</em>"},
    cap(["Gece ikide arkadaşın arıyor: “Hayırdır?” İngilizcede “Is it charity?” denmez 😂 (hayır = charity)",
         "Bir şey mi oldu?: What's up?",
         "Her şey yolunda mı?: Is everything okay?",
         "Neler oluyor?: What's going on?",
         "", "Kaydet 📌 Sen en son ne zaman “hayırdır” dedin? 👇"], 'nasil'), 'Hayırdır (deneme)')

reel('2026-12-13', {
    'id': 'd08-quiz-ick', 'template': 'quiz', 'hook': "‘The ick’<br><em>ne demek?</em>",
    'options': ['Hasta olmak', 'Bir anda soğumak'], 'answer': 1,
    'explain': '<b>the ick</b> = bir anda soğumak, itici gelmek.',
    'cover': "‘The ick’<br><em>ne demek?</em>"},
    cap(["İlk buluşma güzel gidiyordu, sonra ağzı açık yemek yedi 😬 İşte buna “the ick” denir.",
         "the ick = ani soğuma, bir anda itici gelmek.",
         "“He chewed with his mouth open. Instant ick.”",
         "“He gave me the ick.” = Beni soğuttu.",
         "", "Sana en hızlı ick veren şey ne? 😄👇"], 'guncel'), 'the ick (deneme)')

reel('2026-12-14', {
    'id': 'd09-urun-onmyway', 'template': 'urun', 'hook': 'Mesajı tamamla.<br><em>Goof baksın.</em>',
    'sentence': "Sorry, I'm <span class='blank'></span> my way!", 'options': ['on', 'in', 'at'], 'pick': 1, 'right': 0,
    'fix': "Sorry, I'm " + OK.format('on') + ' my way!',
    'explain': "Yoldayım: <b>I'm on my way</b>. <b>in</b> değil.", 'scene': 'scene_daily', 'features': FEAT,
    'cover': "‘Yoldayım’<br><em>nasıl yazılır?</em>"},
    cap(["Geç kaldın, mesaj atıyorsun: “I'm ___ my way!” 🏃",
         "Doğrusu: I'm on my way! Kısaca: omw.",
         "Gerçekten yoldaysan: “Be there in 5!” (5 dakikaya oradayım)",
         "", "LINGOOF'ta yanlış şıkta Goof nedenini Türkçe açıklar. Hata yap. Düzelt. Devam et. İlk dersler ücretsiz, link profilde 📲"],
        'urun'), "Uygulamada: I'm on my way (deneme)")

reel('2026-12-16', {
    'id': 'd10-pov-buyrun', 'template': 'pov', 'hook': "POV: Erasmus'ta<br><em>Türk gecesi</em>",
    'them_name': 'SOFIA · İSPANYA', 'them_avatar': 'char_sofia', 'them': 'Is this baklava? Can I try?',
    'wrong_tag': 'ÇOK DÜZ', 'wrong': 'Yes. Take it.', 'right': 'Of course! Help yourself!',
    'explain': 'Bizim <b>buyrun</b>: <b>Help yourself!</b> Çekinme, al demek.',
    'cover': "‘Buyrun!’<br><em>nasıl denir?</em>"},
    cap(["Erasmus'ta Türk gecesi: masada baklava, börek, sarma 🇹🇷 Misafir soruyor: “Can I try?”",
         "“Yes. Take it.” biraz soğuk durur. Bizim “Buyrun!” İngilizcede:",
         "Help yourself! = Buyrun, çekinme, al.",
         "Dig in! = Hadi başlayın!",
         "", "Yabancı arkadaşlarına hangi Türk yemeğini tattırırdın? 👇"], 'erasmus'), 'Buyrun: Help yourself (deneme)')

reel('2026-12-18', {
    'id': 'd11-hata-meeting', 'template': 'hata', 'hook': 'Toplantı isterken<br><em>1 hata</em> var.',
    'wrong': 'Can we make a meeting?', 'fix': 'Can we set up a meeting?',
    'explain': 'Toplantı ayarlamak: <b>set up a meeting</b>. <b>make</b> değil.', 'goof_size': 360,
    'cover': "‘Toplantı yapalım’<br><em>nasıl denir?</em>"},
    cap(["“Toplantı yapalım mı?” derken “make a meeting” deme 🙅",
         "Toplantı ayarlamak: set up a meeting ya da schedule a meeting.",
         "Kısa bir görüşme için: “Can we hop on a quick call tomorrow?”",
         "Toplantıdaysan: “I'm in a meeting.”",
         "", "Stajyer arkadaşına gönder 📌"], 'is'), 'Set up a meeting (deneme)')

reel('2026-12-20', {
    'id': 'd12-nasil-rezil', 'template': 'nasil', 'hook': "‘Rezil oldum’<br><em>nasıl denir?</em>", 'literal': 'I became disgraced!',
    'hook_size': 100,
    'options': [{'en': 'So embarrassing!', 'tr': 'Rezil oldum!'},
                {'en': 'I wanted to vanish.', 'tr': 'Yer yarılsın!'},
                {'en': "I'm so embarrassed.", 'tr': 'Çok utandım.'}],
    'cover': "‘Rezil oldum’<br><em>nasıl denir?</em>"},
    cap(["Herkesin önünde düştün, mesajı yanlış gruba attın, hocanın adını karıştırdın 🫠 “Rezil oldum” İngilizcede:",
         "So embarrassing! · I'm so embarrassed. · I wanted to vanish. (yer yarılsın, içine gireyim)",
         "“I became disgraced” dersen olay büyür 😂",
         "", "Senin en rezil anın neydi? İngilizce anlat 👇"], 'nasil'), 'Rezil oldum (deneme)')

reel('2026-12-21', {
    'id': 'd13-quiz-bet', 'template': 'quiz', 'hook': "‘Library at 8?’<br><em>‘Bet.’</em>",
    'options': ['Bahse girerim.', 'Tamam, anlaştık.'], 'answer': 1,
    'explain': 'Mesajda <b>Bet.</b> = tamam, olur. Bahisle ilgisi yok.',
    'cover': "‘Bet.’<br><em>ne demek?</em>"},
    cap(["Arkadaşın yazdı: “Library at 8?” Cevap: “Bet.” 🤝",
         "Bahse girmiyor; Gen Z mesajlaşmasında “Bet.” = tamam, anlaştık, olur.",
         "Daha resmî bir yerde: “Sounds good!”",
         "", "Sen mesajda “tamam” için ne yazıyorsun: ok, k, bet? 👇"], 'guncel'), 'Bet. (deneme)')

reel('2026-12-23', {
    'id': 'd14-urun-swap', 'template': 'urun', 'hook': 'Vardiya değiş.<br><em>Goof baksın.</em>',
    'sentence': "Could I swap shifts <span class='blank'></span> Leo?", 'options': ['with', 'to', 'for'], 'pick': 1, 'right': 0,
    'fix': 'Could I swap shifts ' + OK.format('with') + ' Leo?',
    'explain': 'Vardiya değişmek: <b>swap shifts with</b> biri.', 'scene': 'scene_career', 'features': FEAT,
    'cover': 'Vardiya<br><em>değişmek</em>'},
    cap(["Work & Travel'da hafta sonu boş gün mü lazım? Müdürüne:",
         "“Could I swap shifts with Leo?” = Leo'yla vardiya değiştirebilir miyim?",
         "swap = değiş tokuş etmek, shift = vardiya.",
         "", "LINGOOF'ta Work & Travel yolu var: yanlış şıkta Goof nedenini Türkçe açıklıyor, sonra Goof'la sesli prova. "
         "İlk dersler ücretsiz, link profilde 📲"], 'urun'), 'Uygulamada: swap shifts (deneme)')

reel('2026-12-25', {
    'id': 'd15-nasil-kafadengi', 'template': 'nasil', 'hook': "‘Kafa dengi’<br><em>nasıl denir?</em>", 'literal': 'Head balanced!',
    'hook_size': 100,
    'options': [{'en': 'We just click.', 'tr': 'Hemen anlaştık.'},
                {'en': 'My kind of person!', 'tr': 'Tam benlik biri!'},
                {'en': 'She gets me.', 'tr': 'Beni anlıyor.'}],
    'cover': "‘Kafa dengi’<br><em>nasıl denir?</em>"},
    cap(["“Kafa dengi” İngilizcede “head balanced” değil 😂",
         "Hemen anlaştık: We just click.",
         "Tam benlik biri: She's my kind of person!",
         "Beni anlıyor: She gets me.",
         "", "Kafa dengin olan arkadaşını etiketle 💜👇"], 'nasil'), 'Kafa dengi (deneme)')

reel('2026-12-27', {
    'id': 'd16-pov-quitegood', 'template': 'pov', 'hook': "POV: İngiliz hocan<br><em>ödevine baktı</em>",
    'them_name': 'MR HUGHES · LONDRA', 'them_avatar': 'char_role_c', 'them': 'Your essay is quite good.',
    'wrong_tag': 'ÇOK SEVİNDİ', 'wrong': "So it's perfect? Thanks!", 'right': 'Thanks! What could I improve?',
    'explain': "İngiltere'de <b>quite good</b> çoğu zaman 'fena değil' demek.",
    'cover': "‘Quite good’<br><em>övgü mü?</em>"},
    cap(["İngiliz hocan “Your essay is quite good” dedi. Kutlama yapma 😅",
         "İngiltere'de quite good çoğu zaman “fena değil, idare eder” demek; ABD'de ise daha çok “oldukça iyi”.",
         "En iyi cevap: “Thanks! What could I improve?”",
         "", "İngiltere'de okumak isteyen arkadaşına gönder 📌"], 'yurtdisi'), 'Quite good (deneme)')

reel('2026-12-28', {
    'id': 'd17-hata-thirdyear', 'template': 'hata', 'hook': 'Mülakatta<br><em>1 hata</em> var.',
    'wrong': "I'm a third class student.", 'fix': "I'm a third-year student.",
    'explain': '3. sınıf: <b>third-year</b>. <b>class</b> ders ya da şube demek.',
    'cover': "‘3. sınıfım’<br><em>nasıl denir?</em>"},
    cap(["Work & Travel ya da Erasmus mülakatında “3. sınıfım” derken “third class” deme 🙅 (third-class, “kalitesiz” anlamına da gelir 😅)",
         "Doğrusu: I'm a third-year student. → I'm a third-year engineering student.",
         "ABD'de: freshman (1), sophomore (2), junior (3), senior (4).",
         "", "Sen kaçıncı sınıftasın? İngilizce yaz 👇"], 'wat'), 'Third-year student (deneme)')

reel('2026-12-30', {
    'id': 'd18-quiz-lowkey', 'template': 'quiz', 'hook': "‘Lowkey’<br><em>ne demek?</em>",
    'options': ['Çok, aşırı', 'İçten içe, biraz'], 'answer': 1,
    'explain': '<b>lowkey</b> = içten içe, belli etmeden. Tersi: <b>highkey</b>.',
    'cover': "‘Lowkey’<br><em>ne demek?</em>"},
    cap(["“I'm lowkey excited for 2027” ne demek? 🎆",
         "lowkey = içten içe, belli etmeden, biraz → İçten içe heyecanlıyım.",
         "Tersi: highkey = açık açık, resmen → “I highkey need a vacation.”",
         "", "Sen 2027 için neye lowkey heyecanlısın? 👇"], 'guncel'), 'lowkey (deneme)')

reel('2026-12-31', {
    'id': 'd19-nasil-niceyillara', 'template': 'nasil', 'hook': "‘Nice yıllara!’<br><em>nasıl denir?</em>", 'literal': 'To nice years!',
    'hook_size': 100,
    'options': [{'en': 'Happy New Year!', 'tr': 'Gece yarısı'},
                {'en': "Here's to 2027!", 'tr': 'Kadeh kaldırırken'},
                {'en': 'To many more!', 'tr': 'Doğum gününde'}],
    'cover': "‘Nice yıllara!’<br><em>nasıl denir?</em>"},
    cap(["“Nice yıllara!” İngilizcede “To nice years!” değil 🎆",
         "Gece yarısı: Happy New Year!",
         "Kadeh kaldırırken: Here's to 2027!",
         "Doğum gününde, kutlamada: To many more! (Nice yaşlara!)",
         "", "Mutlu yıllar 💜 2027 hedefini İngilizce yaz, Goof cevaplasın 👇"], 'yeniyil'), 'Nice yıllara (deneme)')


def main():
    plan, posts = [], []
    for r in R:
        it = dict(r['item'], kind='reels')
        assert len(plain(it.get('explain', '')).split()) <= 12, (it['id'], it.get('explain'))
        plan.append(it)
        posts.append({'id': it['id'], 'replaces': None, 'date': r['date'], 'time': TIME, 'kind': 'reels', 'trial': 'SS_PERFORMANCE',
                      'title': r['title'], 'caption': r['caption']})
    for p in posts:
        assert len(re.findall(r'#\w*[^\W\d_]\w*', p['caption'])) <= 5 and len(p['caption']) <= 2200, p['id']
    assert len({p['date'] for p in posts}) == len(posts)
    (HERE / 'deneme.json').write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding='utf-8')
    (HERE / 'deneme_posts.json').write_text(json.dumps(posts, ensure_ascii=False, indent=1), encoding='utf-8')
    print(len(plan), 'deneme Reels')


if __name__ == '__main__':
    main()
