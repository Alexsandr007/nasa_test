$(function () {

    var slides = [];

    $('.slider-main .slide-img').each(function () {
        slides.push({
            src: $(this).data('fullsrc') || $(this).attr('src'),
            alt: $(this).attr('alt') || ''
        });
    });

    if (!slides.length) return;

    var $main = $('.slider-main');
    var $nav = $('.slider-nav');

    $main.slick({
        slidesToShow: 1,
        slidesToScroll: 1,
        arrows: false,
        fade: true,
        asNavFor: '.slider-nav'
    });

    $nav.slick({
        slidesToShow: 5,
        slidesToScroll: 1,
        asNavFor: '.slider-main',
        focusOnSelect: true,
        arrows: false,
        responsive: [
            {
                breakpoint: 600,
                settings: {
                    slidesToShow: 3
                }
            }
        ]
    });

    $('#prevBtn').on('click', function () {
        $main.slick('slickPrev');
    });

    $('#nextBtn').on('click', function () {
        $main.slick('slickNext');
    });

    var cur = 0;

    function openLb(i) {
        cur = i;
        updateLb();
        $('#lightbox').addClass('open');
        $('body').css('overflow', 'hidden');
    }

    function closeLb() {
        $('#lightbox').removeClass('open');
        $('body').css('overflow', '');
    }

    function updateLb() {
        $('#lb-img').attr('src', slides[cur].src).attr('alt', slides[cur].alt);
        $('#lb-counter').text((cur + 1) + ' / ' + slides.length);
    }

    $main.on('click', '.slide-img', function () {
        openLb($main.slick('slickCurrentSlide'));
    });

    $('#lbClose').on('click', closeLb);

    $('#lbPrev').on('click', function () {
        cur = (cur - 1 + slides.length) % slides.length;
        updateLb();
    });

    $('#lbNext').on('click', function () {
        cur = (cur + 1) % slides.length;
        updateLb();
    });

    $('#lightbox').on('click', function (e) {
        if ($(e.target).is('#lightbox')) closeLb();
    });

    $(document).on('keydown', function (e) {
        if (!$('#lightbox').hasClass('open')) return;

        if (e.key === 'Escape') {
            closeLb();
        }
        if (e.key === 'ArrowLeft') {
            cur = (cur - 1 + slides.length) % slides.length;
            updateLb();
        }
        if (e.key === 'ArrowRight') {
            cur = (cur + 1) % slides.length;
            updateLb();
        }
    });

    $('#burger').on('click', function () {
        $('#mobileMenu').toggleClass('open');
    });

    $('#mobileMenu a').on('click', function () {
        $('#mobileMenu').removeClass('open');
    });

});
