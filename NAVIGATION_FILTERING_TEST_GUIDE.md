# 🧪 NAVIGATION & FILTERING TEST GUIDE
## Complete Testing Checklist for Funcle 4x4

**Version:** CSS v6.3  
**Date:** October 21, 2025  
**Status:** Ready for Testing

---

## 🎯 TESTING OBJECTIVES

1. ✅ Verify all navigation links work correctly
2. ✅ Test mega menu dropdowns function properly
3. ✅ Confirm product filtering by type (parts/camping)
4. ✅ Validate category filtering within each type
5. ✅ Test mobile navigation responsiveness
6. ✅ Verify active filter display and removal

---

## 📋 NAVIGATION TESTING

### 1. Main Navigation Links

**Desktop View:**
- [ ] Click "Home" → Goes to homepage (/)
- [ ] Click "Products" → Shows mega menu dropdown
- [ ] Click "Adventure Packages" → Scrolls to packages section on homepage
- [ ] Click "Services" → Goes to /services/
- [ ] Click "About" → Goes to /about/
- [ ] Click "Contact" → Goes to /contact/
- [ ] Click "Request Quote" button → Goes to /contact/quote/

**Expected Behavior:**
- Active page link should be highlighted in red
- Mega menu should appear on hover over "Products"
- "NEW" badge visible on "Adventure Packages"

---

### 2. Mega Menu - Land Cruiser Parts Column

**Test Each Link:**

| Link | URL | Expected Result |
|------|-----|-----------------|
| Engine Parts | `/products/?type=parts&category=engine-parts` | Shows engine parts only |
| Suspension & Steering | `/products/?type=parts&category=suspension-steering` | Shows suspension items |
| Body Parts | `/products/?type=parts&category=body-parts` | Shows body parts |
| View All Parts | `/products/?type=parts` | Shows all vehicle parts |

**Verify:**
- [ ] Red car icon appears in column title
- [ ] Each item has appropriate icon
- [ ] "View All Parts" is styled differently (bold, red)
- [ ] Links highlight on hover
- [ ] Clicking closes the mega menu

---

### 3. Mega Menu - Camping & Adventure Column

**Test Each Link:**

| Link | URL | Expected Result |
|------|-----|-----------------|
| Tents & Shelters | `/products/?type=camping&category=tents-shelters` | Shows tents |
| Sleeping Gear | `/products/?type=camping&category=sleeping-gear` | Shows sleeping bags, pads |
| Cooking Equipment | `/products/?type=camping&category=cooking-equipment` | Shows stoves, coolers |
| Vehicle Gear | `/products/?type=camping&category=vehicle-mounted-gear` | Shows roof racks, etc. |
| Safari Gear | `/products/?type=camping&category=safari-wildlife-gear` | Shows binoculars, etc. |
| View All Camping Gear | `/products/?type=camping` | Shows all camping products |

**Verify:**
- [ ] Green campground icon in column title
- [ ] Each item has relevant icon
- [ ] "View All Camping Gear" is highlighted
- [ ] Smooth hover transitions

---

### 4. Mega Menu - Featured Highlight Column

**Test:**
- [ ] "Adventure Packages" title with star icon
- [ ] Box icon displays (large, red)
- [ ] Text: "Curated bundles with up to 15% savings"
- [ ] "Explore Packages" button present
- [ ] Clicking button scrolls to packages section on homepage
- [ ] Background has gradient (light gray)

---

## 🔍 PRODUCT FILTERING TESTING

### 5. Type Filtering (Parts vs Camping)

**Test URL: `/products/`**

#### A. Vehicle Parts Filter
1. Navigate to: `/products/?type=parts`
2. **Verify:**
   - [ ] Page title: "Land Cruiser Parts"
   - [ ] Subtitle: "Genuine & Aftermarket Parts"
   - [ ] Active filter badge: "🚗 Vehicle Parts" (with red icon)
   - [ ] All products shown have "Vehicle Part" badge (red)
   - [ ] Product count accurate
   - [ ] No camping products visible

**Expected Products:**
- Should see 6 vehicle parts products
- Each should have red "Vehicle Part" badge on image

#### B. Camping Gear Filter
1. Navigate to: `/products/?type=camping`
2. **Verify:**
   - [ ] Page title: "Camping & Adventure Gear"
   - [ ] Subtitle: "Premium Camping & Adventure Equipment"
   - [ ] Active filter badge: "🏕️ Camping Gear" (with green icon)
   - [ ] All products have camping/safari/adventure badges (green/orange/blue)
   - [ ] Product count accurate (should be 14)
   - [ ] No vehicle parts visible

**Expected Products:**
- Should see 14 camping/adventure products
- Badge colors: Green (camping), Orange (safari), Blue (adventure)

---

### 6. Combined Filtering (Type + Category)

**Test Scenarios:**

#### Scenario 1: Parts + Engine Category
- URL: `/products/?type=parts&category=engine-parts`
- **Expected:**
  - [ ] 2 active filter badges: "Vehicle Parts" + "Engine Parts"
  - [ ] Only engine parts shown
  - [ ] Each badge has "×" remove button
  - [ ] Clicking "×" on category keeps type filter
  - [ ] Clicking "×" on type removes both filters

#### Scenario 2: Camping + Tents Category
- URL: `/products/?type=camping&category=tents-shelters`
- **Expected:**
  - [ ] 2 active filter badges: "Camping Gear" + "Tents Shelters"
  - [ ] Only tent products shown (2 products)
  - [ ] Badges removable individually
  - [ ] "Clear All" button removes all filters

---

### 7. Active Filters Display

**Test Filter Badge Display:**

Navigate to: `/products/?type=camping&category=sleeping-gear`

**Verify Active Filters Section:**
- [ ] Gray background bar appears below page header
- [ ] "🔍 Active Filters:" label on left
- [ ] Filter tags display: "🏕️ Camping Gear" + "📁 Sleeping Gear"
- [ ] Each tag has white background, border
- [ ] Hover effect: border color changes
- [ ] "×" button on each tag (red circle)
- [ ] "Clear All" button on right side

**Test Filter Removal:**
- [ ] Click "×" on category → Removes category, keeps type
- [ ] Click "×" on type → Removes both filters (category depends on type)
- [ ] Click "Clear All" → Removes all filters, goes to `/products/`
- [ ] URLs update correctly after each removal

---

## 📱 MOBILE NAVIGATION TESTING

**Resize browser to < 768px or use DevTools mobile emulator**

### 8. Mobile Menu Functionality

**Test Hamburger Menu:**
- [ ] Hamburger icon (3 bars) visible in top-right
- [ ] Desktop menu items hidden
- [ ] Click hamburger → Side menu slides in from right
- [ ] Menu has white background, shadow
- [ ] Toggle bars animate into "×" (cross) when open

**Test Menu Items:**
- [ ] "Home" link works
- [ ] "Products" has chevron (▼) icon
- [ ] Clicking "Products" → Accordion expands (doesn't navigate)
- [ ] Sub-menu shows all 3 columns stacked vertically:
  1. Land Cruiser Parts (white background)
  2. Camping & Adventure (white background)
  3. Featured (highlighted background)
- [ ] Each sub-menu item clickable
- [ ] Clicking sub-item → Closes menu and navigates
- [ ] "Adventure Packages" link works (NEW badge visible)
- [ ] Other links (Services, About, Contact) work
- [ ] "Request Quote" button full-width at bottom

**Test Menu Closing:**
- [ ] Click outside menu → Menu closes
- [ ] Click hamburger again → Menu closes
- [ ] Navigate to page → Menu closes
- [ ] Toggle bars animate back to 3 horizontal bars

---

## 🎨 VISUAL VERIFICATION

### 9. Product Type Badges

**Check Each Product Card:**

**Vehicle Parts:**
- [ ] Badge position: Top-left corner of image
- [ ] Badge color: Red gradient
- [ ] Icon: 🚗 (car icon)
- [ ] Text: "VEHICLE PART" (uppercase, small)
- [ ] Shadow effect visible

**Camping Gear:**
- [ ] Badge color: Green gradient
- [ ] Icon: 🏕️ (campground icon)
- [ ] Text: "CAMPING"

**Safari Gear:**
- [ ] Badge color: Orange gradient
- [ ] Icon: 🔭 (binoculars icon)
- [ ] Text: "SAFARI"

**Adventure Equipment:**
- [ ] Badge color: Blue gradient
- [ ] Icon: ⛰️ (mountain icon)
- [ ] Text: "ADVENTURE"

**Featured Badge:**
- [ ] Position: Top-right corner (not left)
- [ ] Color: Yellow (#ffc107)
- [ ] Text color: Black
- [ ] Text: "FEATURED"

---

## 🔗 URL PATTERN VERIFICATION

### 10. Test URL Parameters

**Valid URL Patterns:**

```
Base:
/products/

Type Filters:
/products/?type=parts
/products/?type=camping

Category Filters (Parts):
/products/?type=parts&category=engine-parts
/products/?type=parts&category=suspension-steering
/products/?type=parts&category=body-parts

Category Filters (Camping):
/products/?type=camping&category=tents-shelters
/products/?type=camping&category=sleeping-gear
/products/?type=camping&category=cooking-equipment
/products/?type=camping&category=camp-furniture
/products/?type=camping&category=navigation-safety
/products/?type=camping&category=lighting
/products/?type=camping&category=vehicle-mounted-gear
/products/?type=camping&category=outdoor-clothing
/products/?type=camping&category=safari-wildlife-gear
/products/?type=camping&category=backpacks-bags

Search + Filters:
/products/?type=camping&q=tent
/products/?type=parts&category=engine-parts&q=filter

Sort + Filters:
/products/?type=camping&sort=price
/products/?type=parts&sort=-price
```

**Test Each Pattern:**
- [ ] URL loads without errors
- [ ] Correct products displayed
- [ ] Active filters shown correctly
- [ ] Filter badges match URL parameters
- [ ] Page title reflects filters

---

## 🧮 DATA VERIFICATION

### 11. Product Counts

**Check these counts match expectations:**

| Filter | Expected Count |
|--------|----------------|
| All Products | 20 |
| Vehicle Parts (`?type=parts`) | 6 |
| Camping Gear (`?type=camping`) | 14 |
| Engine Parts | ~2 |
| Tents & Shelters | 2 |
| Sleeping Gear | 2 |
| Cooking Equipment | 3 |
| Vehicle-Mounted Gear | 3 |
| Safari Gear | 1 |

**Verify:**
- [ ] Results count displayed: "X products"
- [ ] Count matches actual products shown
- [ ] Pagination works if > 20 products
- [ ] "No products found" shows if 0 results

---

## ⚡ PERFORMANCE TESTING

### 12. Page Load & Interaction Speed

**Test Response Times:**
- [ ] Homepage loads < 2 seconds
- [ ] Product list loads < 3 seconds
- [ ] Mega menu appears instantly on hover
- [ ] Filter application < 1 second
- [ ] Mobile menu animation smooth (no lag)
- [ ] No console errors in browser DevTools
- [ ] No Django errors in terminal

**Check Network Tab:**
- [ ] CSS v6.3 loaded correctly
- [ ] No 404 errors for assets
- [ ] Images load (or placeholders show)
- [ ] JavaScript executes without errors

---

## ✅ COMPREHENSIVE TEST SCENARIOS

### Scenario A: New User Browsing Parts

1. User lands on homepage
2. Hovers over "Products" in navbar
3. Sees mega menu with 3 columns
4. Clicks "Suspension & Steering"
5. **Expected:**
   - Navigates to `/products/?type=parts&category=suspension-steering`
   - Page title: "Land Cruiser Parts"
   - Active filters: "Vehicle Parts" + "Suspension Steering"
   - Products shown: Suspension items only
   - All have red "VEHICLE PART" badge

### Scenario B: User Shopping for Camping Gear

1. User on homepage
2. Clicks "Shop Camping" button in hero section
3. **Expected:**
   - Navigates to `/products/?type=camping`
   - Page title: "Camping & Adventure Gear"
   - Shows all 14 camping products
   - Products have green/orange/blue badges
4. User hovers over "Products" in navbar
5. Clicks "Cooking Equipment" in mega menu
6. **Expected:**
   - URL updates to include category
   - Active filters show both type and category
   - 3 cooking products displayed

### Scenario C: Mobile User Experience

1. User on mobile device (< 768px)
2. Taps hamburger menu
3. Side menu slides in
4. Taps "Products" item
5. **Expected:**
   - Accordion expands showing sub-menus
   - Chevron rotates 180°
   - Doesn't navigate yet
6. User taps "Tents & Shelters"
7. **Expected:**
   - Menu closes
   - Navigates to tents filter page
   - Active filters display correctly

### Scenario D: Filter Refinement

1. User navigates to `/products/?type=camping`
2. Sees 14 camping products
3. Clicks mega menu → "Sleeping Gear"
4. **Expected:**
   - URL: `/products/?type=camping&category=sleeping-gear`
   - 2 products shown (sleeping bags, pads)
5. User clicks "×" on "Sleeping Gear" badge
6. **Expected:**
   - Returns to `/products/?type=camping`
   - Shows all 14 camping products again
7. User clicks "Clear All"
8. **Expected:**
   - Returns to `/products/`
   - Shows all 20 products

---

## 🐛 COMMON ISSUES & SOLUTIONS

### Issue: Mega menu not appearing
**Solution:**
- Hard refresh: Ctrl+F5
- Check CSS v6.3 loaded
- Verify JavaScript no errors
- Test in incognito mode

### Issue: Wrong products showing
**Solution:**
- Check URL parameters
- Verify category slugs match database
- Test filter logic in Django shell
- Check product_type values

### Issue: Mobile menu not working
**Solution:**
- Check JavaScript loaded
- Verify navbarToggle ID exists
- Test toggle animation CSS
- Check for console errors

### Issue: Badges not visible
**Solution:**
- Verify CSS v6.3 loaded
- Check products.css included
- Inspect element for badge HTML
- Test badge positioning styles

---

## 📊 TEST RESULTS TEMPLATE

```
DATE: _______________
TESTER: _______________

NAVIGATION TESTS:
[ ] Desktop navigation (7 tests) - PASS / FAIL
[ ] Mega menu - Parts column (4 tests) - PASS / FAIL
[ ] Mega menu - Camping column (6 tests) - PASS / FAIL
[ ] Mega menu - Featured column (5 tests) - PASS / FAIL
[ ] Mobile navigation (12 tests) - PASS / FAIL

FILTERING TESTS:
[ ] Type filtering - Parts (6 checks) - PASS / FAIL
[ ] Type filtering - Camping (6 checks) - PASS / FAIL
[ ] Combined filtering (6 scenarios) - PASS / FAIL
[ ] Active filters display (8 checks) - PASS / FAIL
[ ] Filter removal (4 tests) - PASS / FAIL

VISUAL TESTS:
[ ] Product type badges (16 checks) - PASS / FAIL
[ ] URL patterns (20 URLs) - PASS / FAIL
[ ] Product counts (9 filters) - PASS / FAIL

PERFORMANCE TESTS:
[ ] Load times (5 tests) - PASS / FAIL
[ ] Network requests (4 checks) - PASS / FAIL

ISSUES FOUND:
1. _________________________________
2. _________________________________
3. _________________________________

OVERALL STATUS: PASS / FAIL
```

---

## 🎯 SUCCESS CRITERIA

**All tests pass when:**
- ✅ All 100+ individual checks completed
- ✅ No console errors
- ✅ No Django errors
- ✅ All navigation links work
- ✅ Filters apply correctly
- ✅ Mobile menu functions properly
- ✅ Product badges display
- ✅ Active filters work
- ✅ URLs are correct
- ✅ Page loads are fast

---

**Status:** Ready for comprehensive testing  
**Version:** CSS v6.3  
**Last Updated:** October 21, 2025

🎉 **Once all tests pass, navigation and filtering system is production-ready!**
