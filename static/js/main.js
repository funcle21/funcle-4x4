/**
 * Funcle 4x4 - Main JavaScript
 * Core functionality for the e-commerce site
 */

// ===== ADVENTURE PACKAGES CAROUSEL =====
let currentPackageSlide = 0;
let packagesPerView = 1; // Full screen - only 1 package visible at a time
let totalPackages = 0;
let autoPlayTimeout = null;
let autoPlayDelay = 10000; // 10 seconds between slides

function updatePackagesPerView() {
    packagesPerView = 1; // Always 1 for full-screen carousel
}

function slidePackages(direction) {
    const track = document.getElementById('packagesTrack');
    if (!track) return;
    
    const items = track.querySelectorAll('.package-carousel-item');
    totalPackages = items.length;
    
    if (totalPackages === 0) return;
    
    updatePackagesPerView();
    const maxSlide = totalPackages - 1;
    
    if (direction === 'next') {
        currentPackageSlide = currentPackageSlide >= maxSlide ? 0 : currentPackageSlide + 1;
    } else if (direction === 'prev') {
        currentPackageSlide = currentPackageSlide <= 0 ? maxSlide : currentPackageSlide - 1;
    }
    
    const translateX = -(currentPackageSlide * 100);
    track.style.transform = `translateX(${translateX}%)`;
    
    updateCarouselIndicators();
    resetAutoPlay();
}

function updateCarouselIndicators() {
    const indicatorsContainer = document.getElementById('carouselIndicators');
    if (!indicatorsContainer || totalPackages === 0) return;
    
    updatePackagesPerView();
    const totalSlides = totalPackages;
    
    indicatorsContainer.innerHTML = '';
    for (let i = 0; i < totalSlides; i++) {
        const indicator = document.createElement('div');
        indicator.className = `carousel-indicator ${i === currentPackageSlide ? 'active' : ''}`;
        indicator.onclick = () => goToPackageSlide(i);
        indicatorsContainer.appendChild(indicator);
    }
}

function goToPackageSlide(index) {
    currentPackageSlide = index;
    const track = document.getElementById('packagesTrack');
    if (!track) return;
    
    const translateX = -(currentPackageSlide * 100);
    track.style.transform = `translateX(${translateX}%)`;
    
    updateCarouselIndicators();
    resetAutoPlay();
}

// Auto-rotate packages carousel
let packageAutoRotate;
function startPackageAutoRotate() {
    packageAutoRotate = setInterval(() => {
        slidePackages('next');
    }, autoPlayDelay); // Auto-play based on delay
}

function stopPackageAutoRotate() {
    if (packageAutoRotate) {
        clearInterval(packageAutoRotate);
        packageAutoRotate = null;
    }
}

function resetAutoPlay() {
    stopPackageAutoRotate();
    startPackageAutoRotate();
}

// Initialize carousel on page load
document.addEventListener('DOMContentLoaded', function() {
    const track = document.getElementById('packagesTrack');
    if (track) {
        const items = track.querySelectorAll('.package-carousel-item');
        totalPackages = items.length;
        updatePackagesPerView();
        updateCarouselIndicators();
        startPackageAutoRotate();
        
        // Pause auto-rotate on hover
        const carouselContainer = document.querySelector('.packages-carousel-container');
        if (carouselContainer) {
            carouselContainer.addEventListener('mouseenter', stopPackageAutoRotate);
            carouselContainer.addEventListener('mouseleave', startPackageAutoRotate);
        }
    }
    
    // Update on window resize
    window.addEventListener('resize', () => {
        updatePackagesPerView();
        updateCarouselIndicators();
        goToPackageSlide(currentPackageSlide);
    });
});

// ===== MOBILE MENU TOGGLE =====
document.addEventListener('DOMContentLoaded', function() {
    const mobileMenuToggle = document.getElementById('mobileMenuToggle');
    const navbarToggle = document.getElementById('navbarToggle');
    const navbarMenu = document.getElementById('navbarMenu');
    const filtersToggle = document.getElementById('filtersToggle');
    const filtersSidebar = document.getElementById('filtersSidebar');
    const filtersClose = document.getElementById('filtersClose');
    
    // Mobile navigation menu (support both IDs for compatibility)
    const menuToggleBtn = navbarToggle || mobileMenuToggle;
    if (menuToggleBtn && navbarMenu) {
        menuToggleBtn.addEventListener('click', function() {
            navbarMenu.classList.toggle('active');
            menuToggleBtn.classList.toggle('active');
            
            // Animate toggle bars
            const toggleBars = menuToggleBtn.querySelectorAll('.toggle-bar');
            if (toggleBars.length === 3) {
                if (navbarMenu.classList.contains('active')) {
                    toggleBars[0].style.transform = 'rotate(45deg) translateY(8px)';
                    toggleBars[1].style.opacity = '0';
                    toggleBars[2].style.transform = 'rotate(-45deg) translateY(-8px)';
                } else {
                    toggleBars[0].style.transform = '';
                    toggleBars[1].style.opacity = '';
                    toggleBars[2].style.transform = '';
                }
            }
        });
    }
    
    // Mobile dropdown toggles
    const dropdownItems = document.querySelectorAll('.nav-item.dropdown');
    dropdownItems.forEach(item => {
        const link = item.querySelector('.nav-link');
        if (link && window.innerWidth <= 768) {
            link.addEventListener('click', function(e) {
                if (window.innerWidth <= 768) {
                    e.preventDefault();
                    item.classList.toggle('active');
                }
            });
        }
    });
    
    // Close mobile menu when clicking outside
    document.addEventListener('click', function(e) {
        if (navbarMenu && navbarMenu.classList.contains('active')) {
            if (!navbarMenu.contains(e.target) && e.target !== menuToggleBtn && !menuToggleBtn.contains(e.target)) {
                navbarMenu.classList.remove('active');
                menuToggleBtn.classList.remove('active');
                
                // Reset toggle bars
                const toggleBars = menuToggleBtn.querySelectorAll('.toggle-bar');
                if (toggleBars.length === 3) {
                    toggleBars[0].style.transform = '';
                    toggleBars[1].style.opacity = '';
                    toggleBars[2].style.transform = '';
                }
            }
        }
    });
    
    // Mobile filters toggle
    if (filtersToggle && filtersSidebar) {
        filtersToggle.addEventListener('click', function() {
            filtersSidebar.classList.add('active');
        });
    }
    
    if (filtersClose && filtersSidebar) {
        filtersClose.addEventListener('click', function() {
            filtersSidebar.classList.remove('active');
        });
    }
});

// ===== SMOOTH SCROLL =====
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const href = this.getAttribute('href');
        if (href !== '#' && document.querySelector(href)) {
            e.preventDefault();
            document.querySelector(href).scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// ===== STICKY NAVBAR =====
window.addEventListener('scroll', function() {
    const navbar = document.getElementById('mainNavbar');
    if (navbar) {
        if (window.scrollY > 100) {
            navbar.classList.add('navbar-scrolled');
        } else {
            navbar.classList.remove('navbar-scrolled');
        }
    }
});

// ===== FORM VALIDATION ENHANCEMENT =====
function validateForm(form) {
    let isValid = true;
    const requiredFields = form.querySelectorAll('[required]');
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            isValid = false;
            field.classList.add('is-invalid');
            showFieldError(field, 'This field is required');
        } else {
            field.classList.remove('is-invalid');
            removeFieldError(field);
        }
    });
    
    // Email validation
    const emailFields = form.querySelectorAll('input[type="email"]');
    emailFields.forEach(field => {
        if (field.value && !isValidEmail(field.value)) {
            isValid = false;
            field.classList.add('is-invalid');
            showFieldError(field, 'Please enter a valid email address');
        }
    });
    
    // Phone validation (Kenyan format)
    const phoneFields = form.querySelectorAll('input[type="tel"], input[name*="phone"]');
    phoneFields.forEach(field => {
        if (field.value && !isValidKenyanPhone(field.value)) {
            isValid = false;
            field.classList.add('is-invalid');
            showFieldError(field, 'Please enter a valid Kenyan phone number');
        }
    });
    
    return isValid;
}

function isValidEmail(email) {
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}

function isValidKenyanPhone(phone) {
    const re = /^(?:\+254|0)[17]\d{8}$/;
    return re.test(phone.replace(/[\s-]/g, ''));
}

function showFieldError(field, message) {
    let errorDiv = field.parentElement.querySelector('.field-error');
    if (!errorDiv) {
        errorDiv = document.createElement('div');
        errorDiv.className = 'field-error';
        field.parentElement.appendChild(errorDiv);
    }
    errorDiv.textContent = message;
}

function removeFieldError(field) {
    const errorDiv = field.parentElement.querySelector('.field-error');
    if (errorDiv) {
        errorDiv.remove();
    }
}

// ===== WHATSAPP DEEP LINK GENERATOR =====
function generateWhatsAppLink(productName, productSku) {
    const phoneNumber = document.querySelector('.whatsapp-float')?.href.match(/\d+/)?.[0] || '254712345678';
    const message = `Hi! I'm interested in ${productName} (SKU: ${productSku}). Can you provide more information?`;
    return `https://wa.me/${phoneNumber}?text=${encodeURIComponent(message)}`;
}

// ===== IMAGE LAZY LOADING =====
if ('IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                if (img.dataset.src) {
                    img.src = img.dataset.src;
                    img.removeAttribute('data-src');
                }
                observer.unobserve(img);
            }
        });
    });
    
    document.querySelectorAll('img[data-src]').forEach(img => {
        imageObserver.observe(img);
    });
}

// ===== PRODUCT IMAGE GALLERY =====
function initProductGallery() {
    const thumbnails = document.querySelectorAll('.thumbnail');
    const mainImage = document.querySelector('#mainImageImg');
    
    if (thumbnails.length && mainImage) {
        thumbnails.forEach(thumb => {
            thumb.addEventListener('click', function() {
                const newSrc = this.querySelector('img').src;
                mainImage.src = newSrc;
                
                // Update active thumbnail
                thumbnails.forEach(t => t.classList.remove('active'));
                this.classList.add('active');
            });
        });
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initProductGallery);

// ===== SEARCH AUTOCOMPLETE (SIMPLE) =====
function initSearchAutocomplete() {
    const searchInput = document.querySelector('input[name="q"]');
    if (!searchInput) return;
    
    let timeout;
    searchInput.addEventListener('input', function() {
        clearTimeout(timeout);
        timeout = setTimeout(() => {
            const query = this.value.trim();
            if (query.length >= 3) {
                // Implement autocomplete logic here
                // For MVP, this is a placeholder
                console.log('Searching for:', query);
            }
        }, 300);
    });
}

document.addEventListener('DOMContentLoaded', initSearchAutocomplete);

// ===== FILTER ACCORDION (MOBILE) =====
function toggleFilterGroup(groupId) {
    const group = document.getElementById(groupId);
    if (group) {
        group.classList.toggle('open');
    }
}

// ===== LOCAL STORAGE UTILITIES =====
const LocalStorage = {
    set(key, value) {
        try {
            localStorage.setItem(key, JSON.stringify(value));
        } catch (e) {
            console.error('Error saving to localStorage:', e);
        }
    },
    
    get(key) {
        try {
            const item = localStorage.getItem(key);
            return item ? JSON.parse(item) : null;
        } catch (e) {
            console.error('Error reading from localStorage:', e);
            return null;
        }
    },
    
    remove(key) {
        try {
            localStorage.removeItem(key);
        } catch (e) {
            console.error('Error removing from localStorage:', e);
        }
    }
};

// ===== QUOTE CART (SESSION STORAGE) =====
const QuoteCart = {
    key: 'funcle_quote_cart',
    
    getItems() {
        return LocalStorage.get(this.key) || [];
    },
    
    addItem(productId, productName, quantity = 1) {
        const items = this.getItems();
        const existingItem = items.find(item => item.id === productId);
        
        if (existingItem) {
            existingItem.quantity += quantity;
        } else {
            items.push({ id: productId, name: productName, quantity });
        }
        
        LocalStorage.set(this.key, items);
        this.updateCartCount();
    },
    
    removeItem(productId) {
        let items = this.getItems();
        items = items.filter(item => item.id !== productId);
        LocalStorage.set(this.key, items);
        this.updateCartCount();
    },
    
    updateCartCount() {
        const items = this.getItems();
        const count = items.reduce((sum, item) => sum + item.quantity, 0);
        const countElements = document.querySelectorAll('.quote-cart-count');
        countElements.forEach(el => {
            el.textContent = count;
            el.style.display = count > 0 ? 'inline' : 'none';
        });
    },
    
    clear() {
        LocalStorage.remove(this.key);
        this.updateCartCount();
    }
};

// Initialize cart count on page load
document.addEventListener('DOMContentLoaded', () => QuoteCart.updateCartCount());

// ===== SCROLL TO TOP BUTTON =====
const scrollToTopBtn = document.createElement('button');
scrollToTopBtn.innerHTML = '<i class="fas fa-arrow-up"></i>';
scrollToTopBtn.className = 'scroll-to-top';
scrollToTopBtn.setAttribute('aria-label', 'Scroll to top');
document.body.appendChild(scrollToTopBtn);

window.addEventListener('scroll', function() {
    if (window.scrollY > 500) {
        scrollToTopBtn.classList.add('visible');
    } else {
        scrollToTopBtn.classList.remove('visible');
    }
});

scrollToTopBtn.addEventListener('click', function() {
    window.scrollTo({
        top: 0,
        behavior: 'smooth'
    });
});

// ===== ANALYTICS (PLACEHOLDER) =====
function trackEvent(category, action, label) {
    // Placeholder for analytics tracking
    console.log('Event:', category, action, label);
    
    // Example: Google Analytics
    // if (typeof gtag !== 'undefined') {
    //     gtag('event', action, {
    //         'event_category': category,
    //         'event_label': label
    //     });
    // }
}

// ===== UTILITY FUNCTIONS =====
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

function formatPrice(price) {
    return `KES ${parseFloat(price).toLocaleString('en-KE', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    })}`;
}

function formatPhoneNumber(phone) {
    // Convert to +254 format
    phone = phone.replace(/[\s-]/g, '');
    if (phone.startsWith('0')) {
        return '+254' + phone.substring(1);
    } else if (!phone.startsWith('+')) {
        return '+254' + phone;
    }
    return phone;
}

// Export for use in other modules
window.FuncleApp = {
    validateForm,
    generateWhatsAppLink,
    QuoteCart,
    trackEvent,
    formatPrice,
    formatPhoneNumber,
    debounce
};
