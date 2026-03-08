<?php include 'includes/header.php'; ?>

    <!-- Blog Start -->
    <div class="container-fluid py-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 500px;">
                <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5">Blog</h5>
            </div>
            <div class="row g-5" id="blog-container">
                <!-- Blog posts will be loaded here dynamically -->
            </div>
            <div class="row">
                <div class="col-12">
                    <nav class="mt-5" aria-label="Blog sayfalama">
                        <ul class="pagination justify-content-center" id="blog-pagination"></ul>
                    </nav>
                </div>
            </div>
        </div>
    </div>
    <!-- Blog End -->

    <?php include 'includes/footer.php'; ?>