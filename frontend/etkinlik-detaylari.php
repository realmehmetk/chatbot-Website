<?php include 'includes/header.php'; ?>


    <!-- Hero Section Start -->
    <div class="event-detail-hero position-relative overflow-hidden">
        <div class="event-hero-image-container">
            <img id="event-hero-image" class="event-hero-img" src="img/hero.jpg" alt="Event">
        </div>
        <div class="event-hero-overlay"></div>
        <div class="container event-hero-content">
            <div class="row justify-content-center">
                <div class="col-lg-10 text-center">
                    <h1 class="display-3 text-white fw-bold mb-4 animate-fade-in" id="event-detail-title">Etkinlik
                        Başlığı
                        Yükleniyor...</h1>
                    <div
                        class="d-flex justify-content-center align-items-center text-white mb-3 flex-wrap animate-slide-up">
                        <div class="d-flex align-items-center mx-3 mb-2">
                            <i class="fa fa-calendar-alt me-2 fs-5"></i>
                            <span class="fs-5" id="event-detail-date">Tarih</span>
                        </div>
                        <div class="event-hero-divider mx-2"></div>
                        <div class="d-flex align-items-center mx-3 mb-2">
                            <i class="fa fa-map-marker-alt me-2 fs-5"></i>
                            <span class="fs-5" id="event-detail-location">Konum</span>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Hero Section End -->

    <!-- Event Detail Start -->
    <div class="container py-5">
        <div class="row g-5">
            <div class="col-lg-8">
                <!-- Event Content Start -->
                <div class="mb-5 bg-white rounded shadow-sm p-4">
                    <h3 class="mb-4">Etkinlik Hakkında</h3>
                    <div id="event-detail-description">
                        <p>Etkinlik detayları yükleniyor...</p>
                    </div>
                </div>
                <!-- Event Content End -->
            </div>

            <!-- Sidebar Start -->
            <div class="col-lg-4">
                <!-- Info Card Start -->
                <div class="mb-5 bg-light rounded p-4 shadow-sm">
                    <h4 class="d-inline-block text-primary text-uppercase border-bottom border-5 mb-4">Detaylar</h4>
                    <ul class="list-unstyled mb-0">
                        <li class="d-flex justify-content-between border-bottom py-2">
                            <span class="fw-bold">Tarih:</span>
                            <span id="sidebar-date">Yükleniyor...</span>
                        </li>
                        <li class="d-flex justify-content-between border-bottom py-2">
                            <span class="fw-bold">Saat:</span>
                            <span id="sidebar-time">Yükleniyor...</span>
                        </li>
                        <li class="d-flex justify-content-between border-bottom py-2">
                            <span class="fw-bold">Konum:</span>
                            <span id="sidebar-location" class="text-end" style="max-width: 60%;">Yükleniyor...</span>
                        </li>
                        <li class="d-flex justify-content-between py-2">
                            <span class="fw-bold">Ücret:</span>
                            <span>Ücretsiz</span>
                        </li>
                    </ul>
                    <!-- <a href="#" class="btn btn-primary w-100 mt-4 py-2">Kayıt Ol / Katıl</a> -->
                </div>

                <!-- Share Start -->
                <!-- <div class="mb-5 bg-light rounded p-4 shadow-sm">
                    <h4 class="d-inline-block text-primary text-uppercase border-bottom border-5 mb-4">Paylaş</h4>
                    <div class="d-flex">
                        <a class="btn btn-primary btn-square rounded-circle me-2" href="#"><i
                                class="fab fa-twitter"></i></a>
                        <a class="btn btn-primary btn-square rounded-circle me-2" href="#"><i
                                class="fab fa-facebook-f"></i></a>
                        <a class="btn btn-primary btn-square rounded-circle me-2" href="#"><i
                                class="fab fa-linkedin-in"></i></a>
                        <a class="btn btn-primary btn-square rounded-circle" href="#"><i
                                class="fab fa-whatsapp"></i></a>
                    </div>
                </div> -->

                <!-- Recent Post Start -->
                <div class="mb-5">
                    <h4 class="d-inline-block text-primary text-uppercase border-bottom border-5 mb-4">Son Paylaşılanlar
                    </h4>
                    <div id="recent-posts-container">
                        <!-- Recent posts will be loaded here dynamically -->
                    </div>
                </div>
                <!-- Recent Post End -->

                <!-- Category Start -->
                <!-- <div class="mb-5"> -->
                <!-- <h4 class="d-inline-block text-primary text-uppercase border-bottom border-5 mb-4">Kategoriler</h4> -->
                <!-- <div class="d-flex flex-column justify-content-start" id="categories-container"> -->
                <!-- Categories will be loaded here dynamically -->
                <!-- </div> -->
                <!-- </div> -->
                <!-- Category End -->

                <!-- Tags Start -->
                <!-- <div class="mb-5"> -->
                <!-- <h4 class="d-inline-block text-primary text-uppercase border-bottom border-5 mb-4">Etiketler</h4> -->
                <!-- <div class="d-flex flex-wrap m-n1" id="tags-container"> -->
                <!-- Tags will be loaded here dynamically -->
                <!-- </div> -->
                <!-- </div> -->
                <!-- Tags End -->
            </div>
            <!-- Sidebar End -->
        </div>
    </div>
    <!-- Event Detail End -->
<?php include 'includes/footer.php'; ?>
