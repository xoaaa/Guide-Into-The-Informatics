# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define Y = Character("User", color="#FFEE8C")
define L = Character("Ezrin")
define P = Character("Raya", color="#FFB6C1")
define Q = Character("???", color="#F9F9F8")

image L_conflicted_1 = "L_conflicted_1.png"
image L_happy_1 = "L_happy_1.png"
image L_happy_2 = "L_happy_2.png"
image L_happy_3 = "L_happy_3.png"
image L_happy_4 = "L_happy_4.png"
image L_thinking_1 = "L_thinking_1.png"
image L_thinking_4 = "L_thinking_4.png"
image L_thinking_5 = "L_thinking_5.png"
image L_thoughtful_1 = "L_thoughtful_1.png"
image L_thoughtful_3 = "L_thoughtful_3.png"
image P_cross_1 = "P_cross_1.png"
image P_cross_2 = "P_cross_2.png"
image P_cross_3 = "P_cross_3.png"
image P_cross_4 = "P_cross_4.png"
image P_cross_5 = "P_cross_5.png"
image P_happy_1 = "P_happy_1.png"
image P_happy_2 = "P_happy_2.png"
image P_happy_3 = "P_happy_3.png"
image P_happy_4 = "P_happy_4.png"
image P_shock = "P_shock.png"
image P_shock_1 = "P_shock_1.png"
image P_thoughtful_1 = "P_thoughtful_1.png"
image P_thoughtful_2 = "P_thoughtful_2.png"



image splash = "splash.png"
label splashscreen:
    scene black
    with Pause(1)

    show splash with dissolve
    with Pause(2)

    scene black with dissolve
    with Pause(1)

    return

transform half_size:

    zoom 0.58

transform half_size2:

    zoom 0.4175

transform left:

    xpos -400

transform right:

    xpos 400

label start:
    play music "audio/bgmfix.ogg" volume 0.5
    "Selamat Datang!"
    "Hari ini adalah hari pertamamu sebagai mahasiswa baru di Departemen Teknik Informatika."
    "Jika kamu merasa sedikit tersesat, jangan khawatir!"
    "Segera, akan ada teman-teman yang siap membimbingmu."
    "Kami berharap kamu dapat menavigasi perjalanan ini dengan mudah."
    "Selamat bergabung, dan semoga pengalaman ini menjadi awal yang menyenangkan bagi perjalanan akademikmu!"

    scene gedung_depart at half_size

    "..."
    "....."
    "........"

    scene gerbang_depart_infor at half_size

    Q "Ah, HALOOOO!"

    show L_conflicted_1 with dissolve

    
    Q "Maaf ya aku telat!"
    Q "Habis kena macet"

    hide L_conflicted_1
    show L_happy_1

    L "Sebelumnya, izinkan aku memperkenalkan diri. Namaku Ezrin."
    L "Dan kamu? Siapa namamu?"
    $ Y = renpy.input("Nama:   ")

    hide L_happy_1
    show L_happy_3

    L "Salam kenal, [Y]! Senang sekali bisa bertemu denganmu dan selamat datang di Departemen Teknik Informatika!"
    
    show L_happy_1 with dissolve
    hide L_happy_3

    L "Oh ya, aku penasaran, kamu berasal dari jurusan apa sebelumnya?"

    menu:
        "Teknik Informatika":
            jump satu
        "Rekayasa Perangkat Lunak":
            jump dua
        "Rekayasa Kecerdasan Artifisial":
            jump tiga
        "Perbedaan jurusan, prodi, dan departemen tuh apa ya…":
            jump common

    show L_thoughtful_1 with dissolve

    label common:
        L "Departemen adalah subdivisi dari fakultas, sedangkan jurusan/prodi adalah subdivisi dari departemen."
        jump lol

    label lol:
        L "Nah, kamu daftarnya apa?"
        $ jurusan = renpy.input("daftar:   ")
        jump empat

        show L_thoughtful_3 with dissolve

    label satu:
        L "Oh, berarti kamu masuk jurusan Teknik Informatika, yang ada di Departemen Teknik Informatika, dalam Fakultas Teknologi Elektro dan Informatika Cerdas!"
        jump akhir 

    label dua:
        L "Oh, berarti kamu masuk jurusan Rekayasa Perangkat Lunak, yang ada di Departemen Teknik Informatika, dalam Fakultas Teknologi Elektro dan Informatika Cerdas!"
        jump akhir 

    label tiga:
        L "Oh, berarti kamu masuk jurusan Rekayasa Kecerdasan Artifisial, yang ada di Departemen Teknik Informatika, dalam Fakultas Teknologi Elektro dan Informatika Cerdas!"
        jump akhir

    label empat:
        L "Oh, berarti kamu masuk jurusan [jurusan], yang ada di Departemen Teknik Informatika, dalam Fakultas Teknologi Elektro dan Informatika Cerdas!"
        jump akhir

        show L_happy_1 with dissolve

    label akhir:

        L "Yaudah sip, Yuk kita langsung masuk aja!"

        hide L_happy_1 with dissolve

        scene map_atas_depart_infor

    L "Sebelum kita masuk, tau gak kalau gedung ini sebenernya punya beberapa pintu masuk?"

    menu:
        "Gatau":
            jump ab
        "Tau":
            jump ab

    label ab:
        L "Ya pokoknya di gedung informatika ini, ada 3 pintu masuk"

    scene map_depart_yang_ada_panahnya

    L "Sekarang kita lagi ada di sini"

    scene parkir_mobil at half_size

    L "di sebelah kirimu sekarang adalah parkiran mobil dan pintu masuk kantin!"
    L "di sebelah kananmu adalah parkiran motor!"
    L "Selalu ingat untuk membawa STNK asli ya! Di hari biasa, parkiran motor ditutup jam 7 malem!"

    menu:
        "Cepet juga ya tutupnya...":
            jump H
        "Kita bakal di kampus sampe malem?!":
            jump I

    label H:
        show L_thinking_4 with dissolve
        L "Yup! Jadi kamu harus keluarin motor dari parkiran kalo ada acara sampe malem, untuk jaga-jaga aja daripada motormu nginep di sini"

        menu:
            "Ok!":
                jump HI

    label I:
        L "hehe.."

        menu:
            "Hehe..? 😨":
                jump HI

    label HI:
        show L_happy_1
        hide L_thinking_4 with dissolve
        L "Yuk! Kita masuk."

    scene lorong_1 at half_size

    show L_thoughtful_1 with dissolve

    L "Di lorong kananmu, ada kelas IF-108, IF-107, dan IF-106."
    L "IF-107 itu smartclassroom loh!"

    menu:
        "Smartclassroom?":
            jump M
        "Apa bedanya smartclassroom sama kelas biasa?":
            jump N

    label N:
        L "Secara umum, perbedaan utama antara kelas Smart Classroom dan kelas reguler di Teknik Informatika ITS adalah penggunaan teknologi."
        L "Kelas Smart Classroom lebih mengedepankan pembelajaran berbasis teknologi yang mendukung interaktivitas dan fleksibilitas, sementara kelas reguler lebih mengutamakan metode pembelajaran tradisional dengan interaksi langsung di dalam kelas."
        jump M

    label M:
        hide L_thoughtful_1
        show L_thinking_4
        L "Kita langsung masuk aja ya."

    hide L_thinking_4 with dissolve

    scene smartclassroom at half_size

    L "Tada!"
    
    show L_thoughtful_1 with dissolve

    L "Seperti yang kamu lihat, smart classroom dilengkapi dengan smart TV yang touchscreen untuk membantu proses pembelajaran, ruangannya juga keliatan nyaman kan??."
    
    menu:
        "Dingin ya..":
            jump OP
        "Bagus banget…":
            jump OP

    label OP:
        hide L_thoughtful_1
        show L_happy_3
        L "Ya kan?"
        L "Yuk kita ke kelas sebelah."

    hide L_happy_3 with dissolve

    scene kelas_reguler at half_size

    menu:
        "Meja kayu?!?":
            jump QR
        "Mejanya kayu?????":
            jump QR

    label QR:
        show L_happy_1 with dissolve
        L "Ini adalah ruang kelas reguler! Mayoritas semua kelas bentukannya kayak gini."
    
    hide L_happy_1 with dissolve

    scene lorong_2 at half_size
    
    show  L_happy_3 with dissolve
    
    L "Jangan kaget ya kalo nanti kalian di kampus dari pagi sampe malem."
    L "Kelaslah, acaralah, pokoknya ini bakal jadi rumah kedua kalian."
    
    hide L_happy_3
    show L_thoughtful_1

    L "Nah, kalo kamu orangnya suka ngopi, di ujung lorong ini ada fasilitas jumpstart."
    L "Ini adalah vending machine untuk kopi!"

    hide L_thoughtful_1 with dissolve

    scene jumpstart at half_size

    show L_happy_3 with dissolve

    L "Jadi gaada alasan untuk ngantuk kalo di Departemen Teknik Informatika!"

    hide L_happy_3 with dissolve

    menu:
        "Wah.. bakal boros sih aku..":
            jump S

    label S:

        scene pintu_parkir_motor at half_size

        show L_thoughtful_1 with dissolve

        L "Kalo kamu parkir motor, kamu bisa masuk lewat pintu ini!"
        L "Ada 2 pintu masuk dari parkiran motor"
    
    hide L_thoughtful_1 with dissolve

    scene map_atas_depart_infor

    L "Kamu bisa memarkirkannya di depan atau di belakang"
    L "Jadi kamu parkirnya sesuaiin aja sama tempat kelasmu nanti"
    L "Mana yang paling deket."
    
    menu:
        "Kalo pintu yang satu lagi itu di mana kak?":
            jump T

    label T:
        L "Pintu yang di belakang itu langsung tembus ke musholla."
        L "Aku biasanya parkir di pojok situ karena paling deket sama kelasku"
        L "..dan yang paling adem"
        L "Kita coba ke pintu yang di sana ya."

    scene musholla at half_size

    show L_thinking_4 with dissolve

    L "Ini mushollanya!"
    L "Laki-laki wudhu di keran sebelah kanan ini,"
    L "Perempuan di ruangan wudhu di sebelah sana."

    scene toilet_lt1 at half_size

    show L_happy_1 with dissolve

    L "Di toilet juga ada keran untuk wudhu!"

    menu:
        "Kalo tempat kosong itu apa?":
            jump U

    label U:
        L "Ah!"

    hide L_happy_1 with dissolve

    scene plasa_tampak_depan at half_size

    L "Itu plasa supeno! Biasa disingkat plaspen"
    L "itu adalah co working space, ada meja bersama dan tempat charger juga"

    scene plasa at half_size

    show L_happy_1 with dissolve

    L "kalo kamu mau nugas atau kerja kelompok, di sini udah nyaman banget!"
    
    hide L_happy_1
    show L_happy_3
    
    Q "Ezrin!"
    L "Oh, Itu ada temenku!"
    
    hide L_happy_3
    show L_happy_2 at left
    show P_happy_2 at right

    Q "Lagi ngapain kamu!?"

    show L_happy_1 at left with dissolve
    show P_happy_2 at right with dissolve

    L "Aku lagi keliling ngenalin depart infor ke maba ini"

    hide L_happy_1
    hide P_happy_2
    show L_happy_2 at left 
    show P_cross_1 at right

    Q "Loh, maba???"

    menu:
        "Halo..":
            jump V

    show L_happy_2 at left
    hide P_cross_1
    show P_happy_2 at right

    label V:
        Q "Halo!!! Namamu siapa??"
        Y "Haii, aku [Y]"

        hide L_happy_2
        hide P_happy_2
        show L_happy_2 at left
        show P_happy_1 at right

        P "Salam kenal ya [Y]! Aku Raya!"
        P "Aku dari jurusan teknik informatika!"

        hide L_happy_2
        hide P_happy_1
        show L_thinking_1 at left
        show P_cross_2 at right

        L "Kebetulan banget nih ra, gimana kalo kamu perkenalin lantai 2 ke si maba?"
        
        hide L_thinking_4
        hide L_thinking_1
        hide P_cross_2
        show L_thinking_1 at left
        show P_shock at right
        
        P "loh kok jadi aku?!"

        hide P_cross_2
        hide L_thinking_1
        show L_happy_3 at left

        L "Ayolah, aku blom makan mau ke kantin dulu hehe"

        hide P_shock
        hide P_cross_1
        show P_cross_3 at right

        P "dasar melepas tanggung jawab."

        show P_happy_4 at right with dissolve
        hide P_cross_3

        L "Hehee makasi Raya, sebentar aja kok nanti aku balik lagi!"
        P "iya iyaa"

    hide L_happy_3 with dissolve
    hide P_happy_4 with dissolve

    P "Baiklah [Y], yuk kita lanjut berpetualang!"

    scene tangga at half_size

    "[Y] dan Raya berjalan menaiki tangga dan sampai di lantai 2"

    scene lorong_lt2 at half_size

    show P_thoughtful_1 with dissolve

    P "Kalo di lantai 1 isinya kebanyakan ruang kelas, di lantai 2 banyaknya ruangan dosen!"

    hide P_thoughtful_1 with dissolve

    scene toilet_lt2 at half_size
    
    P "Disini juga ada toilet"

    scene ruang_administrasi at half_size

    P "Ada ruang administrasi S1, ruang administrasi S2"

    scene aula_prof_handayani at half_size

    P "Aula prof handayani"
    P "dan ruangan-ruangan lainnya!"

    show P_cross_4 with dissolve

    P "biar gak kelamaan kita langsung ke lantai 3 aja yuk! Lantai yang paling asikk"

    menu :
        "Asik?":
            jump Z

    show P_thoughtful_1 with dissolve

    label Z:
        P "Yup!Nanti kamu bakal liat sendiri"

    hide P_thoughtful_1 with dissolve

    scene lorong_lt3 at half_size2

    show P_cross_5 with dissolve

    P "Selamat datang di lantai 3! Di mana lab-lab berada!"

    menu:
        "Wah, informatika ada labnya?":
            jump A1

    show P_happy_1 with dissolve

    label A1:
        P "iya dong! Walaupun kerjaan kita cuman ngoding doang, kita juga punya lab!"
        P "Total lab yang ada disini berjumlah delapan!"

    hide P_happy_1 with dissolve
    
    scene pemodelan_dan_komputasi_terapan 
    P "Yang pertama ada lab pemodelan dan komputasi terapan"    
    P "Laboratorium ini mewadahi riset dan kerjasama industri di bidang pemodelan & simulasi, peramalan sains, optimasi, serta komputasional saintifik."
    P "Beberapa mata kuliah pendukung yg diajarkan antara lain Matematika Diskrit, Aljabar Linier & Matriks, Teori Graph & Otomata, Komputasi Numerik, Probabilistik & Statistik, Riset Operasi, Pemodelan & Simulasi, Analisis Data Multivariat."
    P "Serta beberapa mata kuliah pasca sarjana lainnya."
    
    scene alpro_1 at half_size2
    P "Yang kedua ada lab algoritma dan pemograman 1"

    scene alpro_2_fiks at half_size2
    P "lab ini ada 2, jadi ada lab alpro 1 dan lab alpro 2"

    scene alpro_dalem at half_size2
    P "Laboratorium Algoritma dan Pemrograman merupakan fasilitas yang mendukung pengembangan keterampilan di bidang algoritma, pemrograman, serta penerapannya dalam berbagai masalah komputasi."
    P "Laboratorium ini memiliki fokus utama dalam memberikan pemahaman mendalam tentang teori algoritma dan teknik pemrograman yang digunakan untuk memecahkan masalah-masalah komputasi yang kompleks."
    P "Mata kuliah yang pendukung yang diajarkan ada struktur data, analisis palgoritma, pemograman berorientasi objek (OOP), pengembangan perangkat lunak, komputasi paralel dan distribusi, algoritma kecerdasan buatan (AI) dan yang lainnya"
    
    scene teknologi_jaringan_dan_keamanan_siber_cerdas at half_size2
    P "Yang ketiga, Laboratorium Teknologi Jaringan dan Keamanan Siber Cerdas atau NETICS"
    P "Laboratorium ini fokus pada penelitian dan pengembangan di bidang jaringan komputer, teknologi informasi, dan sistem komunikasi."
    P "Nama NETICS singkatan dari Network Engineering and Telematics Informatics, yang mencerminkan area riset utamanya."
    P "Laboratorium ini bertujuan untuk menghasilkan riset dan inovasi dalam jaringan komputer, komunikasi data, sistem informasi, dan telematika,"
    P "serta meningkatkan kemampuan mahasiswa dalam menerapkan teori-teori ini di dunia industri dan kehidupan nyata."

    scene komputasi_berbasis_jaringan at half_size2
    P "Yang keempat nih, Laboratorium Komputasi Berbasis Jaringan"
    P "Laboratorium ini fokus pada pengembangan kemampuan lulusan dalam membangun infrastruktur jaringan yang aman, sistem grid, aplikasi jaringan sesuai standar, serta aplikasi multimedia berbasis jaringan."
    P "Mata kuliah yang ditawarkan meliputi berbagai bidang keahlian, seperti komputasi bergerak, sistem terdistribusi, keamanan informasi dan jaringan, jaringan multimedia, komputasi awan, forensik digital,"
    P "komputasi pervasif dan jaringan sensor, serta topik khusus komputasi berbasis jaringan."
    
    scene manajemen_cerdas_informasi at half_size2
    P "Huh..yang kelimaa, Laboratorium Manajemen Cerdas Informasi"
    P "Laboratorium di bidang minat ini fokus pada pengembangan kemampuan lulusan dalam menganalisis, mensintesis, dan mengevaluasi proses bisnis serta sistem informasi pada sistem Enterprise."
    P "Selain itu, laboratorium ini juga menekankan pada implementasi rekayasa pengetahuan dalam aplikasi, investigasi dan evaluasi prosedur standar serta tata kelola teknologi informasi, tata kelola proyek dan sumber daya manusia,"
    P "serta perancangan dan implementasi solusi basis data terdistribusi dan teknologi Big Data."
    P "Mata kuliah yang ditawarkan meliputi sistem enterprise, rekayasa pengetahuan, sistem informasi geografis, audit sistem, tata kelola teknologi informasi, basis data terdistribusi, big data, dan topik khusus manajemen informasi."
    
    scene giga at half_size2
    P "Keenam, Laboratorium Grafika Interaksi dan Game (GIGa)"
    P "Laboratorium ini di bidang minat ini menawarkan bidang keahlian yang ditekankan pada kemampuan lulusan dalam mendesain, mengembangkan dan mendokumentasikan proses pembuatan game sesuai dengan standar."
    P "Serta membuat model 3 dimensi dan pemograman di dalam realitas virtual serta aplikasi realitas virtual 3 dimensi dengan menggunakan game engine."
    P "Lab ini paling ramai peminat lohh!"

    scene kcv at half_size2
    P "Dikit lagiiiiii, yang ini ketujuh ya, Laboratorium Komputasi Cerdas dan Visi"
    
    scene kcv_dalem at half_size2
    P "Laboratorium di bidang minat ini fokus pada pengembangan kemampuan lulusan dalam menganalisis, mensintesis, dan mengevaluasi proses bisnis serta sistem informasi pada sistem Enterprise." 
    P "Selain itu, laboratorium ini juga menekankan pada implementasi rekayasa pengetahuan dalam aplikasi, investigasi dan evaluasi prosedur standar serta tata kelola teknologi informasi, tata kelola proyek dan sumber daya manusia,"
    P "serta perancangan dan implementasi solusi basis data terdistribusi dan teknologi Big Data."
    P "Mata kuliah yang ditawarkan meliputi sistem enterprise, rekayasa pengetahuan, sistem informasi geografis, audit sistem, tata kelola teknologi informasi, basis data terdistribusi, big data, dan topik khusus manajemen informasi."
    
    scene se at half_size2
    P "Akhirnya..Lab terakhir..Laboratorium Rekayasa Perangkat Lunak"
    P "Ini lab yang paling baru dan lab kebanggaan jurusan RPL nihhh!"
    
    scene se_dalem at half_size
    P "Laboratorium ini menawarkan bidang minat yang berfokus pada keahlian dalam pengujian perangkat lunak, pengelolaan proyek perangkat lunak, pengurangan risiko kesalahan perangkat lunak, serta pengembangan perangkat lunak game."
    P "Mata kuliah yang diajarkan mencakup penjaminan mutu perangkat lunak, arsitektur perangkat lunak, evolusi perangkat lunak, konstruksi perangkat lunak, penyempurnaan proses perangkat lunak, ekonomi rekayasa perangkat lunak,"
    P "dan topik khusus dalam rekayasa perangkat lunak (RPL)."
    
    scene lab_pascasarjana_s2 at half_size2
    P "OH IYAA HAMPIR LUPA"
    P "S2 juga punya lab lohh"
    P "Namanya Laboratorium Pascasarjana S2"
    P "Laboratorium ini merupakan fasilitas mahasiswa program master untuk menyelesaikan tugas-tugas kuliah dan tesis seperti studi literatur, ujicoba aplikasi/data, dan penulisan tesis."
    P "Selain laboratorium ini mahasiswa program master dapat juga menggunakan laboratorium bidang minat sesuai dengan bidang penelitian masing- masing."
    
    scene lorong_lt3 at half_size2

    show P_thoughtful_1 with dissolve

    P "Nahh itu dia lab-lab yang ada di Departemen Teknik Informatika"

    menu:
        "WOWW, Banyak banget ya ternyata!":
            jump B1
        "Semuanya keren baanget! bener bener melebihi ekspetasi!":
            jump B1

    hide P_thoughtful_1
    show P_thoughtful_2

    label B1:
        P "Iya kan?!"
        P "Kalian boleh masuk dan main sesuai kebutuhan di lab ini loh!"
        P "Pokoknya bakal seru banget deh!"

    menu :
            "Gak sabar untuk make lab-lab ini!":
                jump C1

    show P_happy_1 with dissolve

    label C1:
        P "Tunggu aja ya!" 
        hide P_happy_1 with dissolve
        hide P_thoughtful_1 
        show P_cross_3
        P "Yah..tanpa sadar ini tempat terakhir tour Departemen Teknik Informatika hari ini!"
        menu:
            "Akhirnya selesai juga..":
                jump D1

    label D1:
        P "..."
        P "Eh, si Ezrin udah ngajak kamu ke kantin belom sih."
        P "Kamu laper gak?"

    menu:
        "Enggak..":
            jump E1
        "Sangat laper!!!!!!!!!!":
            jump F1

    label E1:
        hide P_cross_3
        show P_thoughtful_2
        P "Temenin aku ke kantin yu? Aku traktir!"
        P "Siapa tau ketemu ezrin juga!"
        
    menu:
            "Ok, terima kasih kak!":
                jump kantin
            "Aku bayar sendiri aja kak!":
                jump kantin

    label F1:
        hide P_cross_3
        show P_thoughtful_2
        P "Nah! Sekalian aja yuk kita ke kantin"
        P "Siapa tau ezrin masih di sana"
        menu :
            "Yuk":
                jump kantin

    "mereka pun jalan menuju kantin"

    scene kantin_luar at half_size

    label kantin:
        scene kantin at half_size
        L "Loh, raya! [Y]!"
        show P_happy_4 at right
        show L_happy_1 at left
        L "Udah selesai tournya?"
        P "Udah, Gak selesai2 kamu makan nya?!"
        hide L_happy_1
        show L_conflicted_1 at left
    
        L "Tadi ngantri lama banget soalnya aku beli nasi goreng hehe"
        hide L_conflicted_1
        show L_happy_2 at left
        L "[Y] gimana? Raya ngejelasinnya bener ga?"

        menu:
            "Jelas kok!":
                jump G1
            "Lebih jelas dari kak ezrin":
                jump H1

    label G1:
        hide L_happy_2
        hide P_happy_4
        show P_happy_2 at right
        show L_thinking_1 at left
        L "Hmmm..tumben"

        hide P_happy_2
        show P_shock at right
        P "Tumben?!?"

    label H1:
        hide L_thinking_1
        show L_thinking_5 at left
        hide P_shock
        show P_cross_5 at right
        L "Jahat banget"

    hide L_thinking_5
    show L_happy_2 at left
    hide P_cross_5
    show P_cross_1 at right
    P "Tadi aku udah jelasin semua lab, lantai 2, dan penjelasan semuanya dengan sangat detail"
    hide L_happy_2
   
    show L_happy_3 at left
    hide P_cross_1
    show P_happy_4 at right
    P "Lah kamu di sini cuman mesen nasi goreng itu pun ga datang-datang"
    hide L_happy_3
    show L_happy_4 at left

    L "Yaudah sih gaboleh kah kalau aku laper"
    P "Berisik udh diem aja"

    menu:
        "(berantem terus)":
            jump I1
        "(deket banget ya mereka)":
            jump I1

    label I1:
        hide L_happy_4
        hide P_happy_4
        show L_thoughtful_3 at left
        show P_happy_3 at right
        L "Asik kan depart kita?"
        hide L_thoughtful_3
        show L_happy_3 at left
        hide P_happy_3
        show P_happy_3 at right
        L "Semoga kamu betah ya di sini! Kita baik2 semua kok"
        hide L_happy_3
        show L_happy_3 at left
        hide P_happy_3
        show P_cross_4 at right
        P "Pokoknya kalo ada apa2 tanya kita aja, gausah sungkan!"
        hide L_happy_3
        show L_thoughtful_1 at left
        hide P_cross_4
        show P_happy_3 at right
        L "Oh ya, kamu belom makan kan? Pesen dulu gih!"

        menu:
            "Rekomendasiin makanan dong!":
                jump K1
            "Ada menu apa aja?":
                jump K1

    label K1:
        L "Ada banyak banget!"
        L "Langsung cek aja, menunya di sana"
        $ makanan = renpy.input("Makanan: ")
        
        hide L_thoughtful_1
        show L_happy_3 at left
        show P_thoughtful_1 at right
        hide P_happy_3 


    label L1:
        P "Oh ya, atas kantin juga ada ruangan loh"

        menu:
            "hah? atas? kantin?":
                jump M1

    label M1:
        P "Iyaa, atas kantin ada satu ruangan. Mau liat nggak?"

        menu:
            "Mauuu":
                jump N1
            "Ngga deh capee":
                jump O1
    label O1:
        P "Aduh ayoo, sambil nunggu makanan kita jadi, mending kita liat ruangan yang ada di atas kantin inii"

        menu:
            "Oke deh..":
                jump N1
        
    label N1:

        scene rbtc at half_size
        L "Nah..ini nih ruangan diatas kantin atau yang bisa kita sebut RBTC (Ruang Baca Teknik Informatika) ✨✨"
        L "Biasanya RBTC ini digunakan sebagai tempat untuk belajar, berdiskusi, dan mengakses materi akademik serta referensi terkait teknik informatika."

        menu:
            "Gak nyangka ada ruangan diatas kantin":
                jump P1
            "Gak kalah bagus dengan ruangan yang lain":
                jump P1

    label P1:
        L "Iya kannn"
        P "Iya kannn"


        Q "[makanan]"

        P "Eh itu keknya makananmu deh [Y]"
        P "Yuk kebawah keburu dimarahin"

    scene biarlah_yang_hitam_menjadi_hitam

    "raya, ezrin dan [Y] menghabiskan sore harinya di kantin TC"
    "sembari menunggu mereka sharing-sharing info tentang TC"
    "dan [Y] semakin jatuh cinta dengan departemennya"
    "[Y]"
    "sekali lagi,"
    "selamat ya!"
    "dan semangat berjuang :)"
    
    return

