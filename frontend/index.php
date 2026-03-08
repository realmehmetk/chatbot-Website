<?php include 'includes/header.php'; ?>

    <!-- Hero Start -->
    <div class="container-fluid p-0 mb-5">
        <div id="header-carousel" class="owl-carousel header-carousel position-relative">
            <!-- Carousel items will be loaded here dynamically -->
            <div class="owl-carousel-item position-relative">
                <img class="img-fluid" src="img/hero.jpg" alt="">
                <div class="position-absolute top-0 start-0 w-100 h-100 d-flex align-items-center"
                    style="background: rgba(29, 42, 77, .8);">
                    <div class="container">
                        <div class="row justify-content-start">
                            <div class="col-lg-8">
                                <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5"
                                    style="border-color: rgba(256, 256, 256, .3) !important;">EGE YAPAY ZEKA TOPLULUĞU
                                </h5>
                                <h1 class="display-1 text-white mb-md-4">Yapay Zeka İle Geleceği Tasarla</h1>
                                <div class="pt-2">
                                    <a href="etkinlikler.php"
                                        class="btn btn-primary rounded-pill py-md-3 px-md-5 mx-2">Etkinlikler</a>
                                    <a href="hakkimizda.php"
                                        class="btn btn-outline-light rounded-pill py-md-3 px-md-5 mx-2">Hakkımızda</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Hero End -->

    <!-- About Start -->
    <div class="container-fluid py-5">
        <div class="container">
            <div class="row gx-5 justify-content-center">
                <div class="col-lg-10">
                    <div class="mb-4 text-center">
                        <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5">Hakkımızda</h5>
                        <h1 class="display-4">Ege Üniversitesi Yapay Zeka Topluluğu</h1>
                    </div>
                    <p class="text-center lead mb-5">
                        Ege Yapay Zeka Topluluğu olarak, yapay zeka teknolojilerine ilgi duyan öğrencileri bir araya
                        getirerek, bilgi paylaşımını teşvik etmek, projeler geliştirmek ve geleceğin teknolojilerine yön
                        vermek amacıyla çalışıyoruz. Disiplinler arası bir yaklaşımla, teknolojinin insanlığın yararına
                        kullanımını araştırıyor ve uyguluyoruz.
                    </p>

                    <div class="row g-5">
                        <div class="col-md-6">
                            <div class="bg-light rounded p-5 h-100">
                                <div class="d-inline-flex align-items-center justify-content-center bg-white rounded-circle mb-4"
                                    style="width: 65px; height: 65px;">
                                    <i class="fa fa-bullseye text-primary fs-4"></i>
                                </div>
                                <h4 class="mb-3">Misyonumuz</h4>
                                <p class="mb-0">
                                    Yapay zeka alanında farkındalık yaratmak, üyelerimize teorik ve pratik eğitimler
                                    sunarak yetkinliklerini artırmak ve sektör ile akademi arasında köprü kurarak
                                    inovatif projelerin hayata geçirilmesine öncülük etmektir. Etik değerlere bağlı,
                                    sorgulayan ve üreten bireyler yetiştirmeyi amaçlıyoruz.
                                </p>
                            </div>
                        </div>
                        <div class="col-md-6">
                            <div class="bg-light rounded p-5 h-100">
                                <div class="d-inline-flex align-items-center justify-content-center bg-white rounded-circle mb-4"
                                    style="width: 65px; height: 65px;">
                                    <i class="fa fa-eye text-primary fs-4"></i>
                                </div>
                                <h4 class="mb-3">Vizyonumuz</h4>
                                <p class="mb-0">
                                    Ulusal ve uluslararası düzeyde yapay zeka alanında tanınan, ürettiği projeler ve
                                    yetiştirdiği nitelikli insan kaynağı ile ekosisteme değer katan, sürdürülebilir
                                    kalkınma hedefleri doğrultusunda çözümler üreten öncü bir öğrenci topluluğu
                                    olmaktır.
                                </p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- About End -->

    <!-- Team Start -->
    <div class="container-fluid py-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 500px;">
                <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5">Topluluk Üyelerimiz</h5>
                <h1 class="display-4">Harika Ekibimizle Tanışın</h1>
            </div>
            <div id="team-carousel" class="owl-carousel team-carousel position-relative">
                <!-- Team members will be loaded here dynamically -->
            </div>
        </div>
    </div>
    <!-- Team End -->


    <!-- Blog Start -->
    <div class="container-fluid py-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 500px;">
                <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5">Blog Yazıları</h5>
                <h1 class="display-4">Son Yayınlanan Bloglar</h1>
            </div>
            <div class="row g-5" id="home-blog-container">
                <!-- Blog posts will be loaded here dynamically -->
            </div>
        </div>
    </div>
    <!-- Blog End -->


    <?php include 'includes/footer.php'; ?>