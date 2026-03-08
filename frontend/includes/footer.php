<php>
    <!-- Footer Start -->
    <div class="container-fluid bg-dark text-light mt-5 pt-3">
        <div class="container py-4">
            <div class="row g-5">
                <div class="col-lg-4 col-md-6">
                    <h4 class="text-white mb-4">
                        <img src="img/logo-ai.png" alt="Logo" class="me-2" style="height: 40px;">Ege Yapay Zeka
                        Topluluğu
                    </h4>
                    <p class="mb-4">Yapay zeka teknolojilerine ilgi duyan öğrencileri bir araya getirerek, bilgi
                        paylaşımını teşvik etmek ve geleceğin teknolojilerine yön vermek için çalışıyoruz.</p>
                    <div class="d-flex">
                        <a class="btn btn-lg btn-primary btn-lg-square rounded-circle me-2"
                            href="https://www.linkedin.com/company/egeuniai/" target="_blank" rel="noopener noreferrer">
                            <i class="fab fa-linkedin-in"></i>
                        </a>
                        <a class="btn btn-lg btn-primary btn-lg-square rounded-circle me-2"
                            href="https://www.instagram.com/egeyapayzeka/" target="_blank" rel="noopener noreferrer">
                            <i class="fab fa-instagram"></i>
                        </a>
                    </div>
                </div>

                <div class="col-lg-2 col-md-6">
                    <h5 class="text-white mb-4">Hızlı Linkler</h5>
                    <div class="d-flex flex-column justify-content-start">
                        <a class="text-light mb-2" href="index.php"><i class="fa fa-angle-right me-2"></i>Ana Sayfa</a>
                        <a class="text-light mb-2" href="hakkimizda.php"><i
                                class="fa fa-angle-right me-2"></i>Hakkımızda</a>
                        <a class="text-light mb-2" href="etkinlikler.php"><i
                                class="fa fa-angle-right me-2"></i>Etkinlikler</a>
                        <a class="text-light mb-2" href="blog.php"><i class="fa fa-angle-right me-2"></i>Blog</a>
                    </div>
                </div>

                <div class="col-lg-3 col-md-6">
                    <h5 class="text-white mb-4">Diğer</h5>
                    <div class="d-flex flex-column justify-content-start">
                        <a class="text-light mb-2" href="ekibimiz.php"><i class="fa fa-angle-right me-2"></i>Ekibimiz</a>
                        <a class="text-light mb-2" href="iletisim.php"><i
                                class="fa fa-angle-right me-2"></i>İletişim</a>
                        <a class="text-light mb-2" href="ekibimiz.php"><i class="fa fa-angle-right me-2"></i>Topluluk
                            Üyeleri</a>
                    </div>
                </div>

                <div class="col-lg-3 col-md-6">
                    <h5 class="text-white mb-4">İletişim</h5>
                    <p class="mb-2"><i class="fa fa-map-marker-alt text-primary me-3"></i>Ege Üniversitesi, İzmir</p>
                    <p class="mb-2"><i class="fa fa-envelope text-primary me-3"></i><a href="mailto:contact.egeuniai@gmail.com?subject=Web Sitesinden İletişim">contact.egeuniai@gmail.com</a></p>
                </div>
            </div>
            <div class="row mt-4 pt-4 border-top border-secondary">
                <div class="col-md-6 text-center text-md-start mb-3 mb-md-0 ">
                    <p class="mb-0">&copy; 2026 Ege Yapay Zeka Topluluğu. Tüm hakları saklıdır.</p>
                </div>
                <div class="col-md-6 text-center text-md-end">
                    <div class="footer-legal-links">
                        <a href="kvkk.php" class="text-light me-3 text-decoration-none">KVKK</a>
                        <a href="gizlilik-politikasi.php" class="text-light me-3 text-decoration-none">Gizlilik Politikası</a>
                        <a href="kullanim-kosullari.php" class="text-light text-decoration-none">Kullanım Koşulları</a>
                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Footer End -->


    <!-- Back to Top -->
    <a href="#!" class="btn btn-lg btn-primary btn-lg-square back-to-top"><i class="bi bi-arrow-up"></i></a>


    <!-- JavaScript Libraries -->
    <script src="https://code.jquery.com/jquery-3.4.1.min.js"></script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.0.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="lib/easing/easing.min.js"></script>
    <script src="lib/waypoints/waypoints.min.js"></script>
    <script src="lib/owlcarousel/owl.carousel.min.js"></script>
    <script src="lib/tempusdominus/js/moment.min.js"></script>
    <script src="lib/tempusdominus/js/moment-timezone.min.js"></script>
    <script src="lib/tempusdominus/js/tempusdominus-bootstrap-4.min.js"></script>

    <!-- PocketBase -->
    <script src="https://unpkg.com/pocketbase/dist/pocketbase.umd.js"></script>
    <script src="js/config.js"></script>
    <script src="js/pb.js"></script>

    <script src="js/main.js"></script>

    <!-- ===== AI CHATBOT WIDGET ===== -->
    <link rel="stylesheet" href="css/chatbot.css">

    <!-- Floating toggle button -->
    <button id="chatbot-toggle-btn" title="AI Asistanı Aç/Kapat" aria-label="Chatbot">
        <i class="fa fa-robot cb-icon-chat"></i>
        <i class="fa fa-times cb-icon-close"></i>
        <span class="cb-badge"></span>
    </button>

    <!-- Chat window -->
    <div id="chatbot-window" role="dialog" aria-label="AI Chatbot">
        <!-- Header -->
        <div id="chatbot-header">
            <div class="cb-avatar"><i class="fa fa-robot"></i></div>
            <div class="cb-info">
                <h6>Ege AI Asistanı</h6>
                <span><span class="cb-status-dot"></span> Çevrimiçi</span>
            </div>
            <button id="chatbot-clear-btn" title="Sohbeti Temizle">🗑 Temizle</button>
        </div>

        <!-- Messages -->
        <div id="chatbot-messages"></div>

        <!-- Input -->
        <div id="chatbot-input-area">
            <textarea
                id="chatbot-input"
                rows="1"
                placeholder="Mesajınızı yazın..."
                aria-label="Mesaj gir"
            ></textarea>
            <button id="chatbot-send-btn" aria-label="Gönder">
                <i class="fa fa-paper-plane"></i>
            </button>
        </div>
    </div>

    <script src="js/chatbot.js"></script>
    <!-- ===== / AI CHATBOT WIDGET ===== -->
</body>

</html>
</php>