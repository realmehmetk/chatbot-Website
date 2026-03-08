<php>
<?php
$currentPage = basename($_SERVER['PHP_SELF']);
function navActive(string $page, string $currentPage): string
{
    return $page === $currentPage ? ' active' : '';
}
?>
    <!DOCTYPE html>
<html lang="tr">

<head>
    <meta charset="utf-8">
    <title>Ege Yapay Zeka Topluluğu</title>
    <meta content="width=device-width, initial-scale=1.0" name="viewport">

    <!-- Favicon -->
    <link href="img/favicon.ico" rel="icon">

    <!-- Google Web Fonts -->
    <link rel="preconnect" href="https://fonts.gstatic.com">
    <link
        href="https://fonts.googleapis.com/css2?family=Roboto+Condensed:wght@400;700&family=Roboto:wght@400;700&display=swap"
        rel="stylesheet">

    <!-- Icon Font Stylesheet -->
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/5.15.0/css/all.min.css" rel="stylesheet">
    <link href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.4.1/font/bootstrap-icons.css" rel="stylesheet">

    <!-- Libraries Stylesheet -->
    <link href="lib/owlcarousel/assets/owl.carousel.min.css" rel="stylesheet">
    <link href="lib/tempusdominus/css/tempusdominus-bootstrap-4.min.css" rel="stylesheet" />

    <!-- Customized Bootstrap Stylesheet -->
    <link href="css/bootstrap.min.css" rel="stylesheet">

    <link href="css/style.css" rel="stylesheet">
</head>

<body>
    <!-- Topbar Start -->
    <div class="container-fluid py-2 border-bottom d-none d-lg-block">
        <div class="container">
            <div class="row">
                <div class="col-md-6 text-center text-lg-start mb-2 mb-lg-0">
                    <div class="d-inline-flex align-items-center">

                        <a class="text-decoration-none text-body px-3" href="mailto:contact.egeuniai@gmail.com?subject=Web Sitesinden İletişim"><i
                                class="bi bi-envelope me-2"></i>contact.egeuniai@gmail.com</a>
                    </div>
                </div>
                <div class="col-md-6 text-center text-lg-end">
                    <div class="d-inline-flex align-items-center">

                        <a class="text-body px-2" href="https://www.linkedin.com/company/egeuniai/" target="_blank">
                            <i class="fab fa-linkedin-in"></i>
                        </a>
                        <a class="text-body px-2" href="https://www.instagram.com/egeyapayzeka/" target="_blank">
                            <i class="fab fa-instagram"></i>
                        </a>

                    </div>
                </div>
            </div>
        </div>
    </div>
    <!-- Topbar End -->


    <!-- Navbar Start -->
    <div class="container-fluid sticky-top bg-white shadow-sm">
        <div class="container">
            <nav class="navbar navbar-expand-lg bg-white navbar-light py-3 py-lg-0">
                <a href="index.php" class="navbar-brand d-flex align-items-center">
                    <img src="img/logo-ai.png" alt="Logo" class="me-3"
                        style="height: 60px; filter: drop-shadow(0 2px 4px rgba(0,0,0,0.1));">
                    <h1 class="m-0 text-uppercase text-primary" style="font-size: 2rem; letter-spacing: 1px;">Ege Yapay
                        Zeka Topluluğu</h1>
                </a>
                <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarCollapse">
                    <span class="navbar-toggler-icon"></span>
                </button>
                <div class="collapse navbar-collapse" id="navbarCollapse">
                    <div class="navbar-nav ms-auto py-0">
                        <a href="index.php" class="nav-item nav-link<?php echo navActive('index.php', $currentPage); ?>">Ana Sayfa</a>
                        <a href="hakkimizda.php" class="nav-item nav-link<?php echo navActive('hakkimizda.php', $currentPage); ?>">Hakkında</a>
                        <a href="etkinlikler.php" class="nav-item nav-link<?php echo navActive('etkinlikler.php', $currentPage); ?>">Etkinlikler</a>
                        <a href="blog.php" class="nav-item nav-link<?php echo navActive('blog.php', $currentPage); ?>">Blog</a>
                        <a href="ekibimiz.php" class="nav-item nav-link<?php echo navActive('ekibimiz.php', $currentPage); ?>">Ekibimiz</a>
                        <a href="iletisim.php" class="nav-item nav-link<?php echo navActive('iletisim.php', $currentPage); ?>">İletişim</a>
                    </div>
                </div>
            </nav>
        </div>
    </div>
    <!-- Navbar End -->


    

</php>