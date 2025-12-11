# ------------------------------------------------------------
# InnerWorld Ana Senaryo (Tertemiz, Hatasız)
# ------------------------------------------------------------

default player_name = "Derin"

# Pozisyon Tanımları
define offscreenleft = Position(xalign=-0.5, yalign=0.5)
define offscreenright = Position(xalign=1.5, yalign=0.5)

# Karakterler
define d = Character("[player_name]")
define m = Character("Mert")
define ce = Character("Ceren")
define eg = Character("Ege")
define ke = Character("Kerem")
define ar = Character("Aras")
define n = Character("", what_prefix="", what_suffix="")
define mi = Character("Mert’in İç Sesi", italic=True)
define di = Character("İç Sesin", italic=True)

# ------------------------------------------------------------
# OYUNCU İSMİ SEÇİMİ
# ------------------------------------------------------------
label choose_name:
    $ player_name = renpy.input("İsmin ne olsun?")
    $ player_name = player_name.strip()
    if player_name == "":
        $ player_name = "Derin"
    return

# ------------------------------------------------------------
# BAŞLANGIÇ
# ------------------------------------------------------------
label start:

    call choose_name

    scene bg_classroom

    di "Sınıfa girdiğim anda bir sessizlik çarptı yüzüme…"
    di "Bazı günler, bazı insanların yükü daha ağır olur."

    show mert_neutral at left
    n "Sınıfın köşesinde Mert, başını öne eğmiş, defterine bakıyordu."

    show bullies_teasing at right

    eg "Ne oldu Mert, yine mi yanlış yazdın?"
    ke "Bu çocuk kalem bile tutamıyor."
    ar "Bırakın ya, konuşamıyor bile."

    mi "Lütfen bugün olmasın… bir gün olsun rahat geçsin…"

    show ceren_worried at offscreenleft
    ce "[player_name]… bakar mısın? Mert yine kötü durumda."
    ce "Bir şey yapmazsak daha kötü olacak gibi."

    di "İçimde bir sıkışma hissi… Bugün ne yapacağım?"

    menu:
        "Mert’in yanına git":
            jump go_to_mert
        "Ceren’e: Boş ver deyip geç":
            jump ignore_ceren
        "Zorbaların yanına gidip ne olduğunu sor":
            jump ask_bullies
        "Hiçbir şey yapma":
            jump do_nothing_first

# ------------------------------------------------------------
# CEREN'İ İHMAL ETME
# ------------------------------------------------------------
label ignore_ceren:

    ce "… Pek iyi bir karar olduğunu sanmıyorum ama…"
    mi "Kimse… yine kimse yok."
    jump bad_ending_1

# ------------------------------------------------------------
# MERT İLE KONUŞMA
# ------------------------------------------------------------
label go_to_mert:

    scene bg_classroom
    show mert_sad at left

    d "Mert… iyi misin?"
    m "Ben… sorun yok…"

    mi "Gerçekten sorun yok değil… ama söyleyemiyorum."

    d "İstersen anlatabilirsin."
    m "Sadece yazmayı deniyordum… ama yine olmadı."

    menu:
        "Beraber deneyelim istersen":
            jump write_together
        "Sıkma canını, ama ben de meşgulüm":
            jump neutral_path
        "Bunu kim yaptı? diye zorbalara git":
            jump confront_bullies
        "Gülüp geç":
            jump laugh_at_mert

# ------------------------------------------------------------
# YARDIM ETME YOLU
# ------------------------------------------------------------
label write_together:

    scene bg_classroom
    show mert_neutral at left

    d "Beraber deneyebiliriz. Hadi aç sayfayı."
    m "Cidden mi? …Teşekkür ederim."
    mi "Biri… gerçekten benimle oturdu."

    jump build_confidence

label build_confidence:

    scene bg_classroom
    show mert_neutral at left
    show ceren_neutral at right

    ce "Harika gidiyorsunuz. Böyle olmalı zaten."

    menu:
        "Zorbalara karşı dur":
            jump good_ending_1
        "Zorbalara sakin şekilde yaklaş":
            jump good_ending_2

# ------------------------------------------------------------
# NÖTR YOL
# ------------------------------------------------------------
label neutral_path:

    scene bg_classroom
    show mert_sitting_sad at left
    mi "Beklediğim gibi… kimse uzun durmaz."

    jump neutral_ending

# ------------------------------------------------------------
# ZORBALARLA YÜZLEŞME
# ------------------------------------------------------------
label confront_bullies:

    scene bg_classroom
    show bullies_angry_group

    d "Bu yaptığınız hiç hoş değil. Mert'i yalnız bırakın."

    eg "Ne oldu? Kahraman mı oldun?"
    ke "Abartıyorsun."
    ar "Herkes biraz dalga geçer."

    menu:
        "Sert tepki ver":
            jump good_ending_1
        "Sakin ve empatik uyarı yap":
            jump good_ending_2
        "Geri çekil":
            jump bad_ending_1
        "Onlarla birlikte gül":
            jump bad_ending_2

# ------------------------------------------------------------
# ZORBALARA SORMA
# ------------------------------------------------------------
label ask_bullies:

    scene bg_classroom
    show bullies_teasing

    d "Ne oluyor burada?"
    eg "Bir şey yok, sadece eğleniyoruz."
    ke "Aynen öyle."
    ar "Mert hassas biraz."

    menu:
        "Sert şekilde karşı çık":
            jump good_ending_1
        "Sakin uyar":
            jump good_ending_2
        "Hiçbir şey demeden geri çekil":
            jump bad_ending_1
        "Gülüp geç":
            jump bad_ending_2

# ------------------------------------------------------------
# MERT'E GÜLME
# ------------------------------------------------------------
label laugh_at_mert:

    scene bg_classroom
    show mert_sad

    d "Haha… boşver ya."
    mi "Kalbim… cidden kırıldı."

    jump bad_ending_2

# ------------------------------------------------------------
# HİÇBİR ŞEY YAPMAMAK
# ------------------------------------------------------------
label do_nothing_first:

    scene bg_classroom
    show mert_sad

    mi "Yine… kimse yok."
    jump bad_ending_1

# ------------------------------------------------------------
# İYİ SON 1 - Sert Durma
# ------------------------------------------------------------
label good_ending_1:

    scene bg_classroom
    show goodending_happy_scene

    m "Teşekkür ederim…"
    ce "İşte pozitif kültür böyle başlar."
    return

# ------------------------------------------------------------
# İYİ SON 2 - Empati
# ------------------------------------------------------------
label good_ending_2:

    scene bg_classroom
    show bullies_sorry

    ar "Sanırım… biraz sert davrandık."
    eg "Evet… kusura bakma Mert."
    ke "Yanlış yaptık."

    m "Gerçekten mi?"
    return

# ------------------------------------------------------------
# NÖTR SON
# ------------------------------------------------------------
label neutral_ending:

    scene bg_classroom
    show mert_sitting_sad

    m "Teşekkür ederim ama… keşke biraz daha kalabilseydin."
    mi "Biraz umut… biraz yalnızlık."
    return

# ------------------------------------------------------------
# KÖTÜ SON 1 - Yalnız Bırakılan Mert
# ------------------------------------------------------------
label bad_ending_1:

    scene bg_classroom
    show mert_sad

    mi "Bugün de olmadı… kimse beni duymuyor."
    ce "[player_name]… keşke bir şey yapsaydın."
    return

# ------------------------------------------------------------
# KÖTÜ SON 2 - Mert Ağlayarak Çıkıyor
# ------------------------------------------------------------
label bad_ending_2:

    scene scene_mert_leaving

    mi "Demek herkes… aynı…"
    ce "[player_name]… bu doğru değildi."
    return


# Giriş logosu tanımı (FKTAL bulutlu olan)
image ui_cover = "images/ui_cover.png"

# Ana menüde kullanılacak blur sınıf resmi
image bg_classroom_blur = "images/bg_classroom_blur.png"

