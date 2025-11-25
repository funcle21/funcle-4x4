# 🎨 CONTACT FORMS - VISUAL REFERENCE GUIDE

## Quick Visual Guide to All Contact & Quote Form Classes

---

## 📧 CONTACT PAGE (contact.html)

### Layout Structure:
```
.contact-section (white background, padding)
└── .contact-layout (2-column grid, gap 32px)
    ├── .contact-form-wrapper (left column - form)
    │   ├── .form-title (1.75rem heading)
    │   ├── .form-description (gray text)
    │   └── [Form fields via crispy_forms]
    │
    └── .contact-info-wrapper (right column - info)
        ├── .info-title (1.75rem heading)
        ├── .contact-methods (flex column, gap 24px)
        │   └── .contact-method (card, hover lift)
        │       ├── .method-icon (50px red circle)
        │       └── .method-details
        │           ├── .method-title (1.1rem heading)
        │           ├── .method-text (gray small text)
        │           └── .method-link (red, arrow →)
        │
        └── .quick-quote-card (red border CTA)
```

### Visual Examples:

**Contact Method Card**:
```
┌─────────────────────────────────────┐
│  🔴     WhatsApp                     │
│ (50px)  Quick responses via WhatsApp│
│         [Chat Now] →                 │
└─────────────────────────────────────┘
Hover: Slight lift + shadow
```

**Quick Quote Card**:
```
┌─────────────────────────────────────┐
│         Need a Quote?               │
│  Already know what parts you need?  │
│    [📄 Request Quote]               │
└─────────────────────────────────────┘
Red border, white background
```

---

## 📝 QUOTE REQUEST PAGE (quote_request.html)

### Layout Structure:
```
.quote-request-section (white background)
└── .quote-form-container (max-width 800px, centered)
    ├── .form-section (margin bottom 32px)
    │   ├── .section-title (1.5rem heading)
    │   ├── .section-description (gray help text)
    │   ├── .form-row (2-column grid)
    │   │   ├── .form-col (email field)
    │   │   └── .form-col (phone field)
    │   │
    │   └── .selected-products-list (scrollable, 400px)
    │       └── .selected-product-item (white card)
    │           ├── .product-checkbox-label (flex)
    │           │   ├── .product-checkbox (20px)
    │           │   └── .product-item-info
    │           │       ├── h5 (product name)
    │           │       ├── .product-sku (gray)
    │           │       └── .product-price (red)
    │           │
    │           └── .product-quantity (flex)
    │               ├── label (Qty:)
    │               └── input (number)
    │
    ├── .additional-products
    │   ├── [Toggle Button]
    │   └── .all-products-list (hidden by default)
    │       ├── .products-search
    │       └── .products-checklist (scrollable 300px)
    │           └── .product-checkbox-item
    │               ├── label
    │               │   ├── checkbox
    │               │   ├── .product-name (bold)
    │               │   └── .product-sku-small (gray)
    │               └── .quantity-input (70px)
    │
    ├── .form-actions (centered)
    │   ├── button.btn.btn-primary (min-width 250px)
    │   └── .form-note (gray help text)
    │
    └── .quote-help (light gray section)
        ├── h3 (Need Help?)
        ├── p (help text)
        └── [Action Buttons]
```

### Visual Examples:

**Selected Product Item**:
```
┌─────────────────────────────────────────┐
│ ☑ Land Cruiser V8 Brake Pads           │
│   SKU: LC-BP-001                        │
│   KSh 12,500                            │
│   Qty: [1] ▲▼                          │
└─────────────────────────────────────────┘
Hover: Shadow effect
```

**Product Checkbox Item (Additional Products)**:
```
┌─────────────────────────────────────────┐
│ ☐ Oil Filter (LC-OF-002)      [1] ▲▼   │
└─────────────────────────────────────────┘
White card, hover shadow
```

**Quote Help Section**:
```
┌─────────────────────────────────────────┐
│         ❓ Need Help?                   │
│  Not sure which parts you need?         │
│  Contact us directly and we'll help     │
│                                         │
│  [💬 Chat on WhatsApp]                 │
│  [✉ Contact Form]                      │
└─────────────────────────────────────────┘
Light gray background, centered
```

---

## 📱 MOBILE RESPONSIVE (< 768px)

### Layout Changes:

**Contact Page**:
```
DESKTOP (> 768px):          MOBILE (< 768px):
┌───────┬───────┐           ┌─────────────┐
│ Form  │ Info  │    →      │    Form     │
│       │       │           ├─────────────┤
└───────┴───────┘           │    Info     │
                            └─────────────┘

Method Cards Stack:         Icons Center:
🔴 WhatsApp                    🔴
   Details          →      WhatsApp
                           Details
```

**Quote Request**:
```
DESKTOP (> 768px):          MOBILE (< 768px):
┌──────┬──────┐            ┌────────────┐
│Email │ Phone│     →      │   Email    │
└──────┴──────┘            ├────────────┤
                           │   Phone    │
                           └────────────┘

Checkbox Items:
☐ Product    [Qty]  →      ☐ Product
                           [Qty ────── ]

Buttons:
[Submit] [Cancel]   →      [Submit────]
                           [Cancel────]
```

---

## 🎨 COLOR REFERENCE

### Icon Colors:
- `.method-icon`: Red circle (#d32f2f) - 50px diameter
- White icon inside: #ffffff
- Hover: Maintains red, card lifts

### Text Colors:
- `.method-title`, `.form-title`: Black (#000000)
- `.method-text`, `.form-description`: Dark gray (#424242)
- `.product-sku`, `.product-sku-small`: Dark gray (#424242)
- `.product-price`: Red (#d32f2f)
- `.method-link`: Red (#d32f2f) → Black on hover
- `.form-note`: Dark gray (#424242)

### Background Colors:
- `.contact-form-wrapper`: White (#ffffff) with shadow
- `.contact-info-wrapper`: Light gray (#f5f5f5)
- `.contact-method`: White (#ffffff) with hover shadow
- `.selected-products-list`: Light gray background (#f5f5f5)
- `.selected-product-item`: White (#ffffff)
- `.quote-help`: Light gray (#f5f5f5)
- `.quick-quote-card`: White with 2px red border

---

## 📐 SIZE REFERENCE

### Icons:
- `.method-icon`: 50px × 50px (circular)
- Icon font size: 1.5rem (24px)

### Typography:
- `.form-title`, `.info-title`: 1.75rem (28px)
- `.section-title`: 1.5rem (24px)
- `.method-title`: 1.1rem (17.6px)
- `.product-name`: 1rem (16px), bold
- `.method-text`, `.product-sku`: 0.875rem (14px)
- `.form-note`: 0.875rem (14px)

### Spacing:
- `.contact-layout` gap: 32px (var(--spacing-xl))
- `.contact-methods` gap: 24px (var(--spacing-lg))
- `.form-section` margin-bottom: 32px
- `.product-checkbox-label` gap: 16px (var(--spacing-md))

### Widths:
- `.quote-form-container`: max-width 800px
- `.quantity-input`: 70px
- Mobile `.form-actions .btn`: 100%
- Desktop `.form-actions .btn`: min-width 250px

### Heights:
- `.selected-products-list`: max-height 400px (scrollable)
- `.products-checklist`: max-height 300px (scrollable)
- `.product-checkbox`: 20px × 20px
- `.product-checkbox-item` checkbox: 18px × 18px

---

## 🎭 INTERACTIVE STATES

### Hover Effects:

**Contact Method Card**:
```
Normal:  [Card]
Hover:   [Card↑] + Shadow
         ↑ 2px lift
```

**Method Link**:
```
Normal:  Call Us →
Hover:   Call Us  →
         Red → Black
         Gap increases 0.5rem → 0.75rem
```

**Product Items**:
```
Normal:  [White Card]
Hover:   [White Card] + Shadow
```

**Buttons**:
```
.btn-primary:
Normal:  Red background
Hover:   Darker red

.btn-outline:
Normal:  White bg, red border
Hover:   Red bg, white text
```

---

## 🔧 UTILITY CLASSES USED

### From Bootstrap/Crispy Forms:
- `.btn` - Button base
- `.btn-sm` - Small button
- `.btn-lg` - Large button
- `.btn-block` - Full width button
- `.form-control` - Form input
- `.form-control-sm` - Small form input

### Custom Utilities:
- `.section-padding` - Standard section padding
- `.container` - Centered container with max-width

---

## ✅ TESTING CHECKLIST

### Desktop Testing:
- [ ] Contact layout shows 2 columns
- [ ] Method icons are 50px red circles
- [ ] Method cards have hover lift effect
- [ ] Method links have arrow animation on hover
- [ ] Quick quote card has red border
- [ ] Form rows show 2 columns
- [ ] Product list scrolls at 400px
- [ ] Quote help section displays centered
- [ ] All buttons have proper hover states

### Mobile Testing (< 768px):
- [ ] Contact layout stacks to 1 column
- [ ] Method icons center properly
- [ ] Form rows stack to 1 column
- [ ] Product checkbox items stack properly
- [ ] Quantity inputs go full width
- [ ] Buttons expand to full width
- [ ] Quote help buttons stack vertically
- [ ] All text remains readable

### Interactive Testing:
- [ ] Product checkboxes toggle properly
- [ ] Quantity inputs accept numbers 1-100
- [ ] "Add More Parts" button toggles list
- [ ] Product search filters items
- [ ] Form submits correctly
- [ ] WhatsApp links open correctly
- [ ] Email/phone links work properly
- [ ] All hover effects smooth (0.3s)

---

## 📝 QUICK REFERENCE TABLE

| Element | Class | Color | Size | Behavior |
|---------|-------|-------|------|----------|
| Method Icon | `.method-icon` | Red circle | 50×50px | Fixed size |
| Method Title | `.method-title` | Black | 1.1rem | Bold |
| Method Link | `.method-link` | Red → Black | 0.875rem | Arrow slide |
| Product Item | `.selected-product-item` | White bg | Full width | Hover shadow |
| Checkbox | `.product-checkbox` | Default | 20×20px | Clickable |
| SKU Text | `.product-sku` | Gray | 0.875rem | Regular |
| Price Text | `.product-price` | Red | 0.875rem | Bold |
| Qty Input | `.quantity-input` | White bg | 70px | Numbers only |
| Form Button | `.btn-primary` | Red | min-250px | Hover darker |
| Help Section | `.quote-help` | Light gray | Full width | Centered |
| Quote Card | `.quick-quote-card` | Red border | Full width | Static |

---

**🎨 All classes are now fully styled and ready for production!**

*This visual guide helps understand the structure and appearance of all contact form elements.*
