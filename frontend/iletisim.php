<?php include 'includes/header.php'; ?>


    <!-- BU SAYFA CONTACT SAYFASI İDİ Contact Start -->
    <div class="container-fluid pt-5">
        <div class="container">
            <div class="text-center mx-auto mb-5" style="max-width: 500px;">
                <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5">Bize Ulasabilirsiniz</h5>
            </div>
            <div class="row justify-content-center">


                <div class="col-lg-4 col-md-6">
                    <div class="bg-light rounded d-flex flex-column align-items-center justify-content-center text-center"
                        style="height: 200px;">
                        <div class="d-flex align-items-center justify-content-center bg-primary rounded-circle mb-4"
                            style="width: 100px; height: 70px; transform: rotate(-15deg);">
                            <i class="fa fa-2x fa-envelope-open text-white" style="transform: rotate(15deg);"></i>
                        </div>
                        <h6 class="mb-0">contact.egeuniai@gmail.com</h6>
                    </div>

                </div>

                <div class="row justify-content-center position-relative">

                    <div class="bg-white rounded p-5 m-5 mb-0">
                        <form id="contact-form">
                            <div class="row g-3">
                                <div class="col-12 col-sm-6">
                                    <input type="text" class="form-control bg-light border-0" id="contact-name"
                                        placeholder="Adınız Soyadınız" required style="height: 55px;">
                                </div>
                                <div class="col-12 col-sm-6">
                                    <input type="email" class="form-control bg-light border-0" id="contact-email"
                                        placeholder="E-posta Adresiniz" required style="height: 55px;">
                                </div>
                                <div class="col-12">
                                    <input type="text" class="form-control bg-light border-0" id="contact-subject"
                                        placeholder="Konu" required style="height: 55px;">
                                </div>
                                <div class="col-12">
                                    <textarea class="form-control bg-light border-0" id="contact-message" rows="5"
                                        required placeholder="Mesajınız"></textarea>
                                </div>
                                <div class="col-12">
                                    <button class="btn btn-primary w-100 py-3" type="submit">Mesajı Gönder</button>
                                </div>
                            </div>
                        </form>
                    </div>

                    <script>
                        document.getElementById('contact-form').addEventListener('submit', async function (e) {
                            e.preventDefault();

                            const btn = this.querySelector('button[type="submit"]');
                            const originalText = btn.innerText;
                            btn.innerText = 'Gönderiliyor...';
                            btn.disabled = true;

                            const formData = {
                                name: document.getElementById('contact-name').value,
                                email: document.getElementById('contact-email').value,
                                subject: document.getElementById('contact-subject').value,
                                message: document.getElementById('contact-message').value
                            };

                            try {
                                await sendContactMessage(formData);
                                alert('Mesajınız başarıyla gönderildi!');
                                this.reset();
                            } catch (error) {
                                alert('Mesaj gönderilirken bir hata oluştu: ' + (error.message || error));
                            } finally {
                                btn.innerText = originalText;
                                btn.disabled = false;
                            }
                        });
                    </script>

                </div>
            </div>
        </div>
    </div>
    <!-- Contact End -->

<?php include 'includes/footer.php'; ?>
