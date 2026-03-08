const pb = new PocketBase(window.APP_CONFIG.API_URL);

// Örnek: Bağlantıyı test etmek için
console.log("PocketBase initialized:", pb);

// Örnek: Blog yazılarını çekmek için fonksiyon
const BLOGS_PER_PAGE = 6;
const EVENTS_PER_PAGE = 6;

async function getBlogs(page = 1) {
    try {
        const result = await pb.collection("blog").getList(page, BLOGS_PER_PAGE, {
            sort: "-created",
        });
        console.log("Bloglar:", result);
        return result;
    } catch (error) {
        console.error("Bloglar çekilirken hata oluştu:", error);
        return { items: [], page: 1, totalPages: 1 };
    }
}

// Örnek: Etkinlikleri çekmek için fonksiyon
async function getEvents(page = 1) {
    try {
        const result = await pb.collection("events").getList(page, EVENTS_PER_PAGE, {
            sort: "-date",
        });
        console.log("Etkinlikler:", result);
        return result;
    } catch (error) {
        console.error("Etkinlikler çekilirken hata oluştu:", error);
        return { items: [], page: 1, totalPages: 1 };
    }
}

async function renderBlogs(page = 1) {
    const container = document.getElementById('blog-container');
    if (!container) return; // Sadece blog sayfasında çalışsın

    const result = await getBlogs(page);

    if (result.items.length === 0) {
        container.innerHTML = '<div class="col-12 text-center"><p>Henüz blog yazısı bulunmamaktadır.</p></div>';
        renderBlogPagination(1, 1);
        return;
    }

    container.innerHTML = result.items.map(blog => {
        const imageUrl = blog.image
            ? `${pb.baseUrl}/api/files/${blog.collectionId}/${blog.id}/${blog.image}`
            : 'img/blog-1.jpg'; // Varsayılan resim

        // İçerikten düz metin al ve kısalt
        const tempDiv = document.createElement('div');
        tempDiv.innerHTML = blog.content;
        const textContent = tempDiv.textContent || tempDiv.innerText || "";
        const shortContent = textContent.length > 100 ? textContent.substring(0, 100) + '...' : textContent;

        return `
        <div class="col-xl-4 col-lg-6">
            <div class="bg-light rounded overflow-hidden">
                <img class="img-fluid w-100" src="${imageUrl}" alt="${blog.title}" style="height: 250px; object-fit: cover;">
                <div class="p-4">
                    <a class="h3 d-block mb-3" href="detay.php?id=${blog.id}">${blog.title}</a>
                    <p class="m-0">${shortContent}</p>
                </div>
            </div>
        </div>
        `;
    }).join('');

    renderBlogPagination(result.totalPages, result.page);
}

function renderBlogPagination(totalPages, currentPage) {
    const container = document.getElementById('blog-pagination');
    if (!container) return;

    if (!totalPages || totalPages <= 1) {
        container.innerHTML = '';
        return;
    }

    const pages = [];
    const maxVisible = 5;
    let start = Math.max(1, currentPage - Math.floor(maxVisible / 2));
    let end = Math.min(totalPages, start + maxVisible - 1);

    if (end - start + 1 < maxVisible) {
        start = Math.max(1, end - maxVisible + 1);
    }

    for (let i = start; i <= end; i += 1) {
        pages.push(i);
    }

    const prevDisabled = currentPage === 1 ? ' disabled' : '';
    const nextDisabled = currentPage === totalPages ? ' disabled' : '';

    const pageLinks = pages.map(page => {
        const active = page === currentPage ? ' active' : '';
        return `
            <li class="page-item${active}">
                <button class="page-link" type="button" data-page="${page}">${page}</button>
            </li>
        `;
    }).join('');

    container.innerHTML = `
        <li class="page-item${prevDisabled}">
            <button class="page-link" type="button" data-page="${currentPage - 1}" aria-label="Onceki">&laquo;</button>
        </li>
        ${pageLinks}
        <li class="page-item${nextDisabled}">
            <button class="page-link" type="button" data-page="${currentPage + 1}" aria-label="Sonraki">&raquo;</button>
        </li>
    `;

    if (!container.dataset.bound) {
        container.addEventListener('click', (event) => {
            const target = event.target.closest('button[data-page]');
            if (!target || target.closest('.disabled')) return;

            const nextPage = Number(target.dataset.page);
            if (!Number.isFinite(nextPage) || nextPage < 1 || nextPage > totalPages) return;

            event.preventDefault();
            const url = new URL(window.location.href);
            url.searchParams.set('page', String(nextPage));
            window.history.replaceState({}, '', url);

            renderBlogs(nextPage);

            const listTop = document.getElementById('blog-container')?.offsetTop || 0;
            window.scrollTo({ top: Math.max(0, listTop - 120), behavior: 'smooth' });
        });
        container.dataset.bound = 'true';
    }
}


// İletişim Formu Gönderme Fonksiyonu
async function sendContactMessage(formData) {
    try {
        const response = await pb.send("/api/contact", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(formData)
        });
        return response;
    } catch (error) {
        console.error("Mesaj gönderme hatası:", error);
        throw error;
    }
}



// Sayfa yüklendiğinde çalıştır
document.addEventListener('DOMContentLoaded', () => {
    const urlParams = new URLSearchParams(window.location.search);
    const initialPage = Number(urlParams.get('page')) || 1;
    renderBlogs(initialPage);
    renderHomeBlogs(); // Homepage blog section
    renderBlogDetail();
    renderRecentPosts(); // Sidebar recent posts
    renderTeamMembers();
    renderEvents(initialPage); // Events page
    renderEventDetail();
    renderEventCarousel(); // Homepage carousel

    // renderCategories ve renderTags fonksiyonlarını burada çağırmıyoruz
    // çünkü detay sayfasında renderBlogDetail içinde çağrılacaklar
    // veya liste sayfasında ayrıca çağrılabilirler.
    if (!document.getElementById('blog-detail-title')) {
        renderCategories();
        renderTags();
    }
});

async function renderEventCarousel() {
    const container = document.getElementById('header-carousel');
    if (!container) return;

    try {
        const records = await pb.collection('events').getList(1, 5, {
            sort: '-date'
        });

        // Eğer kayıt yoksa varsayılanı koru veya gizle
        if (records.items.length === 0) return;

        const html = records.items.map(event => {
            const imageUrl = event.cover_image
                ? `${pb.baseUrl}/api/files/${event.collectionId}/${event.id}/${event.cover_image}?thumb=1200x800`
                : 'img/hero.jpg';

            return `
            <div class="owl-carousel-item position-relative">
                <img class="img-fluid" src="${imageUrl}" alt="${event.title}">
                <div class="position-absolute top-0 start-0 w-100 h-100 d-flex align-items-center">
                    <div class="container">
                        <div class="row justify-content-start">
                            <div class="col-lg-8">
                                <h5 class="d-inline-block text-primary text-uppercase border-bottom border-5 mb-3" style="border-color: rgba(256, 256, 256, .3) !important;">EGE YAPAY ZEKA TOPLULUĞU</h5>
                                <h1 class="display-1 text-white mb-4 fw-bold">${event.title}</h1>
                                <div class="pt-2">
                                    <a href="etkinlik-detaylari.php?id=${event.id}" class="btn btn-primary rounded-pill py-3 px-5 mx-2">Detaylar</a>
                                    <a href="etkinlikler.php" class="btn btn-outline-light rounded-pill py-3 px-5 mx-2">Tüm Etkinlikler</a>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
            `;
        }).join('');

        // Owl Carousel Initialize
        if (window.jQuery) {
            const $carousel = jQuery("#header-carousel");
            $carousel.trigger('destroy.owl.carousel');
            $carousel.html(html);
            $carousel.owlCarousel({
                autoplay: records.items.length > 1,
                autoplayTimeout: 6000,
                autoplayHoverPause: true,
                smartSpeed: 1500,
                items: 1,
                dots: records.items.length > 1,
                loop: records.items.length > 1,
                nav: records.items.length > 1,
                navText: [
                    '<i class="bi bi-chevron-left"></i>',
                    '<i class="bi bi-chevron-right"></i>'
                ],
                animateOut: 'fadeOut',
                animateIn: 'fadeIn'
            });
        }

    } catch (error) {
        console.error("Event Carousel Hatası:", error);
    }
}

async function renderHomeBlogs() {
    const container = document.getElementById('home-blog-container');
    if (!container) return;

    try {
        const result = await pb.collection('blog').getList(1, 3, {
            sort: '-created',
        });

        if (result.items.length === 0) {
            container.innerHTML = '<div class="col-12 text-center"><p>Henüz blog yazısı bulunmamaktadır.</p></div>';
            return;
        }

        container.innerHTML = result.items.map(blog => {
            const imageUrl = blog.image
                ? `${pb.baseUrl}/api/files/${blog.collectionId}/${blog.id}/${blog.image}`
                : 'img/blog-1.jpg';

            // İçerikten düz metin al ve kısalt
            const tempDiv = document.createElement('div');
            tempDiv.innerHTML = blog.content;
            const textContent = tempDiv.textContent || tempDiv.innerText || "";
            const shortContent = textContent.length > 100 ? textContent.substring(0, 100) + '...' : textContent;

            return `
            <div class="col-xl-4 col-lg-6">
                <div class="bg-light rounded overflow-hidden">
                    <img class="img-fluid w-100" src="${imageUrl}" alt="${blog.title}" style="height: 250px; object-fit: cover;">
                    <div class="p-4">
                        <a class="h3 d-block mb-3" href="detay.php?id=${blog.id}">${blog.title}</a>
                        <p class="m-0">${shortContent}</p>
                    </div>
                </div>
            </div>
            `;
        }).join('');

    } catch (error) {
        console.error("Home Blog Hatası:", error);
    }
}


async function getBlogById(id) {
    try {
        const record = await pb.collection('blog').getOne(id, {
            expand: 'author,category,tag',
        });
        return record;
    } catch (error) {
        console.error("Blog detayı çekilirken hata oluştu:", error);
        return null;
    }
}

async function renderBlogDetail() {
    const titleElement = document.getElementById('blog-detail-title');
    if (!titleElement) return; // Sadece detay sayfasında çalışsın

    // URL'den id parametresini al
    const urlParams = new URLSearchParams(window.location.search);
    const id = urlParams.get('id');

    if (!id) {
        document.getElementById('blog-detail-container').innerHTML = '<p>Blog yazısı bulunamadı.</p>';
        return;
    }

    const blog = await getBlogById(id);

    if (!blog) {
        document.getElementById('blog-detail-container').innerHTML = '<p>Blog yazısı yüklenirken bir hata oluştu.</p>';
        return;
    }

    // Başlık
    titleElement.textContent = blog.title;

    // Resim
    const imageElement = document.getElementById('blog-detail-image');
    if (blog.image) {
        imageElement.src = `${pb.baseUrl}/api/files/${blog.collectionId}/${blog.id}/${blog.image}`;
        imageElement.style.display = 'block';
    } else {
        imageElement.style.display = 'none';
    }

    // İçerik
    const contentElement = document.getElementById('blog-detail-content');
    contentElement.innerHTML = blog.content;

    // Tarih (created alanını formatla)
    const dateElement = document.getElementById('blog-detail-date');
    if (dateElement) {
        const date = new Date(blog.created);
        dateElement.innerHTML = `<i class="far fa-calendar text-primary me-1"></i> ${date.toLocaleDateString('tr-TR', { year: 'numeric', month: 'long', day: 'numeric' })}`;
    }

    // Yazar Bilgisi
    const authorElement = document.getElementById('blog-detail-author');
    const authorImgElement = document.getElementById('blog-detail-author-img');

    if (blog.expand && blog.expand.author) {
        const author = blog.expand.author;
        if (authorElement) {
            authorElement.textContent = author.name || author.username || 'Admin';
        }

        if (authorImgElement) {
            if (author.avatar) {
                authorImgElement.src = `${pb.baseUrl}/api/files/${author.collectionId}/${author.id}/${author.avatar}`;
            } else {
                authorImgElement.src = 'img/user.jpg';
            }
        }
    } else {
        // Yazar bilgisi yoksa varsayılan değerleri ata
        if (authorElement) {
            authorElement.textContent = 'Admin';
        }
        if (authorImgElement) {
            authorImgElement.src = 'img/user.jpg';
        }
    }

    // Kategorileri Render Et (Sadece bu blog için)
    const categoriesContainer = document.getElementById('categories-container');
    if (categoriesContainer) {
        if (blog.expand && blog.expand.category && blog.expand.category.length > 0) {
            categoriesContainer.innerHTML = blog.expand.category.map(category => `
                <a class="h5 bg-light rounded py-2 px-3 mb-2" href="blog.html?category=${category.id}">
                    <i class="fa fa-angle-right me-2"></i>${category.name}
                </a>
            `).join('');
        } else {
            categoriesContainer.innerHTML = '<p>Kategori yok.</p>';
        }
    }

    // Etiketleri Render Et (Sadece bu blog için)
    const tagsContainer = document.getElementById('tags-container');
    if (tagsContainer) {
        if (blog.expand && blog.expand.tag && blog.expand.tag.length > 0) {
            tagsContainer.innerHTML = blog.expand.tag.map(tag => `
                <a href="blog.html?tag=${tag.id}" class="btn btn-primary m-1">${tag.name}</a>
            `).join('');
        } else {
            tagsContainer.innerHTML = '<p>Etiket yok.</p>';
        }
    }
}

async function renderRecentPosts() {
    const container = document.getElementById('recent-posts-container');
    if (!container) return; // Sadece ilgili container varsa çalışsın

    // URL'den mevcut post id'sini al (varsa hariç tutmak için)
    const urlParams = new URLSearchParams(window.location.search);
    const currentId = urlParams.get('id');

    try {
        // Son 5 blog yazısını çek
        const result = await pb.collection('blog').getList(1, 5, {
            sort: '-created',
            filter: currentId ? `id != "${currentId}"` : '',
        });

        if (result.items.length === 0) {
            container.innerHTML = '<p>Başka yazı bulunamadı.</p>';
            return;
        }

        container.innerHTML = result.items.map(blog => {
            const imageUrl = blog.image
                ? `${pb.baseUrl}/api/files/${blog.collectionId}/${blog.id}/${blog.image}`
                : 'img/blog-1.jpg'; // Varsayılan resim

            return `
                <div class="d-flex rounded overflow-hidden mb-3">
                    <img class="img-fluid" src="${imageUrl}" style="width: 100px; height: 100px; object-fit: cover;" alt="${blog.title}">
                    <a href="detay.php?id=${blog.id}" class="h5 d-flex align-items-center bg-light px-3 mb-0 w-100">
                        ${blog.title}
                    </a>
                </div>
            `;
        }).join('');

    } catch (error) {
        console.error("Son yazılar çekilirken hata oluştu:", error);
        container.innerHTML = '<p>Yazılar yüklenemedi.</p>';
    }
}

async function renderCategories() {
    const container = document.getElementById('categories-container');
    if (!container) return;

    try {
        const records = await pb.collection('categories').getFullList({
            sort: 'name',
        });

        if (records.length === 0) {
            container.innerHTML = '<p>Kategori bulunamadı.</p>';
            return;
        }

        container.innerHTML = records.map(category => `
            <a class="h5 bg-light rounded py-2 px-3 mb-2" href="blog.html?category=${category.id}">
                <i class="fa fa-angle-right me-2"></i>${category.name}
            </a>
        `).join('');

    } catch (error) {
        console.error("Kategoriler çekilirken hata oluştu:", error);
        // Hata durumunda sessiz kal veya kullanıcıya bildir
    }
}

async function renderTags() {
    const container = document.getElementById('tags-container');
    if (!container) return;

    try {
        const records = await pb.collection('tag').getFullList({
            sort: 'name',
        });

        if (records.length === 0) {
            container.innerHTML = '<p>Etiket bulunamadı.</p>';
            return;
        }

        container.innerHTML = records.map(tag => `
            <a href="blog.html?tag=${tag.id}" class="btn btn-primary m-1">${tag.name}</a>
        `).join('');

    } catch (error) {
        console.error("Etiketler çekilirken hata oluştu:", error);
    }
}

async function renderTeamMembers() {
    const container = document.getElementById('team-carousel');
    if (!container) return;

    try {
        const records = await pb.collection('team_members').getFullList({
            sort: 'created',
        });

        if (records.length === 0) {
            container.innerHTML = '<div class="col-12 text-center"><p>Henüz ekip üyesi bulunmamaktadır.</p></div>';
            return;
        }

        const html = records.map(member => {
            const imageUrl = member.photo
                ? `${pb.baseUrl}/api/files/${member.collectionId}/${member.id}/${member.photo}`
                : 'img/team-1.jpg';

            return `
                <div class="team-item">
                    <div class="row g-0 bg-light rounded overflow-hidden">
                        <div class="col-12 col-sm-5 h-100">
                            <img class="img-fluid h-100" src="${imageUrl}" style="object-fit: cover; min-height: 300px;">
                        </div>
                        <div class="col-12 col-sm-7 h-100 d-flex flex-column">
                            <div class="mt-auto p-4">
                                <h3>${member.name}</h3>
                                <h6 class="fw-normal fst-italic text-primary mb-4">${member.role}</h6>
                                <p class="m-0">Ege Yapay Zeka Topluluğu</p>
                            </div>
                            <div class="d-flex mt-auto border-top p-4">
                                <a class="btn btn-lg btn-primary btn-lg-square rounded-circle" href="${member.linkedin_url}" target="_blank"><i class="fab fa-linkedin-in"></i></a>
                            </div>
                        </div>
                    </div>
                </div>
             `;
        }).join('');

        // Owl Carousel'i manuel olarak başlat
        // Önce varsa destroy et (gerçi sayfa yeni yüklendiğinde gerekmeyebilir ama güvenli olsun)
        if (window.jQuery) {
            const $carousel = jQuery(".team-carousel");
            $carousel.trigger('destroy.owl.carousel');
            $carousel.html(html);
            $carousel.owlCarousel({
                autoplay: true,
                smartSpeed: 1000,
                margin: 45,
                dots: false,
                loop: true,
                nav: true,
                navText: [
                    '<i class="bi bi-arrow-left"></i>',
                    '<i class="bi bi-arrow-right"></i>'
                ],
                responsive: {
                    0: {
                        items: 1
                    },
                    768: {
                        items: 2
                    },
                    992: {
                        items: 3
                    }
                }
            });
        }

    } catch (error) {
        console.error("Ekip üyeleri çekilirken hata oluştu:", error);
    }
}

async function renderEvents(page = 1) {
    const container = document.getElementById('events-container');
    if (!container) return;

    try {
        const result = await getEvents(page);

        if (result.items.length === 0) {
            container.innerHTML = '<div class="col-12 text-center"><p>Henüz etkinlik bulunmamaktadır.</p></div>';
            renderEventsPagination(1, 1);
            return;
        }

        container.innerHTML = result.items.map(event => {
            const imageUrl = event.cover_image
                ? `${pb.baseUrl}/api/files/${event.collectionId}/${event.id}/${event.cover_image}`
                : 'img/blog-1.jpg'; // Fallback image

            const date = new Date(event.date);
            const formattedDate = date.toLocaleDateString('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' });

            // Strip HTML for summary
            const tempDiv = document.createElement('div');
            tempDiv.innerHTML = event.description;
            const textContent = tempDiv.textContent || tempDiv.innerText || "";
            const shortDescription = textContent.length > 100 ? textContent.substring(0, 100) + '...' : textContent;

            return `
                <div class="col-lg-4 col-md-6">
                    <div class="event-card rounded overflow-hidden shadow-sm position-relative">
                        <div class="event-card-img-wrapper">
                            <img class="event-card-img" src="${imageUrl}" alt="${event.title}">
                            <div class="event-date-badge">
                                <i class="fa fa-calendar-alt me-1"></i>${formattedDate}
                            </div>
                        </div>
                        <div class="p-4 d-flex flex-column h-100">
                            <h4 class="mb-3">${event.title}</h4>
                            <p class="mb-3 text-muted flex-grow-1">${shortDescription}</p>
                            <div class="d-flex justify-content-between align-items-center mt-3 pt-3 border-top">
                                <small class="text-primary"><i class="fa fa-map-marker-alt me-2"></i>${event.location}</small>
                                <a class="btn btn-sm btn-primary rounded-pill px-3 stretched-link" href="etkinlik-detaylari.php?id=${event.id}">
                                    Detaylar <i class="bi bi-arrow-right ms-1"></i>
                                </a>
                            </div>
                        </div>
                    </div>
                </div>
            `;
        }).join('');

        renderEventsPagination(result.totalPages, result.page);

    } catch (error) {
        console.error("Etkinlikler çekilirken hata oluştu:", error);
        container.innerHTML = '<p>Etkinlikler yüklenemedi.</p>';
    }
}

function renderEventsPagination(totalPages, currentPage) {
    const container = document.getElementById('events-pagination');
    if (!container) return;

    if (!totalPages || totalPages <= 1) {
        container.innerHTML = '';
        return;
    }

    const pages = [];
    const maxVisible = 5;
    let start = Math.max(1, currentPage - Math.floor(maxVisible / 2));
    let end = Math.min(totalPages, start + maxVisible - 1);

    if (end - start + 1 < maxVisible) {
        start = Math.max(1, end - maxVisible + 1);
    }

    for (let i = start; i <= end; i += 1) {
        pages.push(i);
    }

    const prevDisabled = currentPage === 1 ? ' disabled' : '';
    const nextDisabled = currentPage === totalPages ? ' disabled' : '';

    const pageLinks = pages.map(page => {
        const active = page === currentPage ? ' active' : '';
        return `
            <li class="page-item${active}">
                <button class="page-link" type="button" data-page="${page}">${page}</button>
            </li>
        `;
    }).join('');

    container.innerHTML = `
        <li class="page-item${prevDisabled}">
            <button class="page-link" type="button" data-page="${currentPage - 1}" aria-label="Onceki">&laquo;</button>
        </li>
        ${pageLinks}
        <li class="page-item${nextDisabled}">
            <button class="page-link" type="button" data-page="${currentPage + 1}" aria-label="Sonraki">&raquo;</button>
        </li>
    `;

    if (!container.dataset.bound) {
        container.addEventListener('click', (event) => {
            const target = event.target.closest('button[data-page]');
            if (!target || target.closest('.disabled')) return;

            const nextPage = Number(target.dataset.page);
            if (!Number.isFinite(nextPage) || nextPage < 1 || nextPage > totalPages) return;

            event.preventDefault();
            const url = new URL(window.location.href);
            url.searchParams.set('page', String(nextPage));
            window.history.replaceState({}, '', url);

            renderEvents(nextPage);

            const listTop = document.getElementById('events-container')?.offsetTop || 0;
            window.scrollTo({ top: Math.max(0, listTop - 120), behavior: 'smooth' });
        });
        container.dataset.bound = 'true';
    }
}

async function renderEventDetail() {
    const titleElement = document.getElementById('event-detail-title');
    if (!titleElement) return; // Sadece etkinlik detay sayfasında çalışsın

    // URL'den id parametresini al
    const urlParams = new URLSearchParams(window.location.search);
    const id = urlParams.get('id');

    if (!id) {
        document.getElementById('event-detail-description').innerHTML = '<p>Etkinlik bulunamadı.</p>';
        return;
    }

    try {
        const event = await pb.collection('events').getOne(id);

        // Başlık
        titleElement.textContent = event.title;

        // Hero Image
        const heroImage = document.getElementById('event-hero-image');
        if (event.cover_image && heroImage) {
            const imageUrl = `${pb.baseUrl}/api/files/${event.collectionId}/${event.id}/${event.cover_image}`;
            heroImage.src = imageUrl;
            heroImage.alt = event.title;
        }

        // İçerik (Description)
        const contentElement = document.getElementById('event-detail-description');
        if (contentElement) {
            contentElement.innerHTML = event.description;
        }

        const date = new Date(event.date);
        const dateStr = date.toLocaleDateString('tr-TR', { year: 'numeric', month: 'long', day: 'numeric' });
        const timeStr = date.toLocaleTimeString('tr-TR', { hour: '2-digit', minute: '2-digit' });

        // Hero Bölümü Bilgileri
        const dateElement = document.getElementById('event-detail-date');
        if (dateElement) dateElement.textContent = dateStr;

        const locationElement = document.getElementById('event-detail-location');
        if (locationElement) locationElement.textContent = event.location;

        // Sidebar Bilgileri
        const sidebarDate = document.getElementById('sidebar-date');
        if (sidebarDate) sidebarDate.textContent = dateStr;

        const sidebarTime = document.getElementById('sidebar-time');
        if (sidebarTime) sidebarTime.textContent = timeStr;

        const sidebarLocation = document.getElementById('sidebar-location');
        if (sidebarLocation) sidebarLocation.textContent = event.location;

    } catch (error) {
        console.error("Etkinlik detayı çekilirken hata oluştu:", error);
        const descEl = document.getElementById('event-detail-description');
        if (descEl) descEl.innerHTML = '<p>Etkinlik yüklenirken bir hata oluştu.</p>';
    }
}
