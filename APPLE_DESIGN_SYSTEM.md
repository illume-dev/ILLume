# Apple-Style Design System for GROW Analytics

## 🎨 **Design Philosophy**

**Simplicity • Clarity • Precision**

Inspired by Apple's design principles:
- Extreme restraint in color
- Generous whitespace
- Perfect typography
- Subtle blur effects
- Minimal decoration
- Purposeful interactions

---

## 📐 **Layout System**

### **Spacing Scale**
```css
0.5 = 2px   (space-y-0.5)
1   = 4px   (gap-1)
2   = 8px   (p-2)
3   = 12px  (px-3, py-3)
4   = 16px  (p-4)
6   = 24px  (p-6)
8   = 32px  (p-8)
12  = 48px  (py-12)
16  = 64px  (h-16)
```

### **Container Widths**
- Sidebar: `w-60` (240px)
- Content: `max-w-7xl` (1280px)
- Cards: `rounded-2xl` (16px radius)
- Buttons: `rounded-lg` (8px radius)

---

## 🎨 **Color Palette - Ultra Minimal**

### **Primary Colors**
```css
/* Backgrounds */
Primary BG: bg-white dark:bg-black
Secondary BG: bg-gray-50 dark:bg-gray-950
Card BG: bg-white dark:bg-gray-900

/* Borders */
Light border: border-gray-200 dark:border-gray-800
Subtle border: border-gray-100 dark:border-gray-900

/* Text */
Heading: text-gray-900 dark:text-white
Body: text-gray-700 dark:text-gray-300
Muted: text-gray-500 dark:text-gray-500
Disabled: text-gray-400 dark:text-gray-700
```

### **Accent Colors (Minimal Use)**
```css
/* Active/Selected State */
Active: bg-gray-900 dark:bg-white
Active Text: text-white dark:text-black

/* Status (Only When Necessary) */
Success: bg-green-500 (for indicators only)
Warning: bg-orange-500 (for alerts only)
Error: bg-red-500 (for errors only)

/* NO gradients, NO multi-colors */
```

---

## 🔤 **Typography**

### **Font System**
```css
/* Use system fonts (SF Pro style) */
font-family: -apple-system, BlinkMacSystemFont, "SF Pro Display", 
             "Segoe UI", Roboto, Oxygen, Ubuntu, sans-serif;

/* Font Sizes */
xs:   12px (text-xs)
sm:   14px (text-sm)
base: 16px (text-base)
lg:   18px (text-lg)
xl:   20px (text-xl)
2xl:  24px (text-2xl)
3xl:  30px (text-3xl)

/* Font Weights */
Regular:  font-normal (400)
Medium:   font-medium (500)
Semibold: font-semibold (600)
Bold:     font-bold (700)
```

### **Type Scale**
```css
/* Headings */
H1: text-3xl font-bold
H2: text-2xl font-bold
H3: text-xl font-semibold
H4: text-lg font-semibold

/* Body */
Body: text-sm font-normal
Small: text-xs font-medium
```

---

## 🧩 **Component Patterns**

### **Cards**
```jsx
<div className="bg-white dark:bg-gray-900 rounded-2xl p-6 border border-gray-200 dark:border-gray-800">
  {/* Content */}
</div>
```

### **Buttons**

**Primary Button**
```jsx
<button className="px-4 py-2.5 bg-gray-900 dark:bg-white text-white dark:text-black text-sm font-semibold rounded-lg hover:bg-gray-800 dark:hover:bg-gray-100 transition-all">
  Action
</button>
```

**Secondary Button**
```jsx
<button className="px-4 py-2.5 bg-gray-100 dark:bg-gray-800 text-gray-900 dark:text-white text-sm font-medium rounded-lg hover:bg-gray-200 dark:hover:bg-gray-700 transition-all">
  Action
</button>
```

**Ghost Button**
```jsx
<button className="px-4 py-2.5 text-gray-700 dark:text-gray-300 text-sm font-medium rounded-lg hover:bg-gray-100 dark:hover:bg-gray-900 transition-all">
  Action
</button>
```

### **Input Fields**
```jsx
<input className="w-full px-4 py-2.5 bg-gray-50 dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-gray-900 dark:focus:ring-white" />
```

### **Navigation Items**

**Active State**
```jsx
<button className="bg-gray-900 dark:bg-white text-white dark:text-black">
  Dashboard
</button>
```

**Inactive State**
```jsx
<button className="text-gray-700 dark:text-gray-300 hover:bg-gray-100 dark:hover:bg-gray-900">
  Dashboard
</button>
```

---

## 🎭 **Effects**

### **Glassmorphism (Subtle)**
```css
/* Sidebar/Header */
bg-white/80 dark:bg-black/80
backdrop-blur-2xl
border-gray-200/50 dark:border-gray-800/50
```

### **Shadows (Minimal)**
```css
/* Light shadow */
shadow-sm

/* Card shadow */
shadow-md (rarely used)

/* NO heavy shadows */
```

### **Borders**
```css
/* Standard */
border border-gray-200 dark:border-gray-800

/* Subtle */
border border-gray-100 dark:border-gray-900

/* Invisible */
border border-transparent
```

---

## 🎬 **Animations**

### **Transitions**
```css
/* Standard */
transition-all duration-200

/* Smooth */
transition-colors duration-300

/* Spring (sidebar) */
type: "spring", stiffness: 400, damping: 40
```

### **Hover States**
```css
/* Scale (subtle) */
hover:scale-[1.02]

/* Opacity */
hover:opacity-80

/* Background */
hover:bg-gray-100 dark:hover:bg-gray-900
```

---

## 📱 **Sidebar Specifications**

```jsx
Width: 240px (w-60)
Background: bg-white/80 dark:bg-black/80 backdrop-blur-2xl
Border: border-r border-gray-200/50

/* Brand Section */
Height: 64px (h-16)
Padding: px-6
Font: text-xl font-semibold

/* Navigation */
Padding: px-3 py-4
Item Spacing: space-y-1
Item Padding: px-3 py-2
Font: text-sm font-medium
Icon Size: 18px
Border Radius: rounded-lg

/* Pro Button */
Padding: px-4 py-2.5
Font: text-sm font-semibold
Border Radius: rounded-lg
```

---

## 📊 **Dashboard Components**

### **Metric Cards**
```jsx
<div className="bg-white dark:bg-gray-900 rounded-2xl p-6 border border-gray-200 dark:border-gray-800">
  <div className="text-sm font-medium text-gray-500 mb-2">Label</div>
  <div className="text-3xl font-bold text-gray-900 dark:text-white">Value</div>
  <div className="text-xs text-gray-500 mt-2">Subtext</div>
</div>
```

### **Charts**
```css
Background: bg-white dark:bg-gray-900
Border: border border-gray-200 dark:border-gray-800
Padding: p-6
Border Radius: rounded-2xl
Grid Lines: stroke="#e5e7eb" opacity={0.3}
Axes: stroke="#9ca3af"
Chart Color: #111827 (gray-900)
```

---

## 🎯 **Headers**

### **Page Header**
```jsx
<div className="sticky top-0 z-40 bg-white/80 dark:bg-gray-900/80 backdrop-blur-2xl border-b border-gray-200 dark:border-gray-800">
  <div className="px-6 lg:px-8 py-4">
    <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Title</h1>
    <p className="text-sm text-gray-500 dark:text-gray-500 mt-0.5">Subtitle</p>
  </div>
</div>
```

---

## 🔘 **Icons**

### **Icon Set**
Use Lucide React with these specifications:
```jsx
size={18}        // Standard nav icons
size={16}        // Small icons
size={20}        // Card icons
strokeWidth={2}  // Consistent stroke
```

### **Icon Usage**
- Dashboard: LayoutGrid
- Upload: ArrowUpCircle
- Preview: FileText
- Visualizations: BarChart3
- Forecasting: TrendingUp
- AI Analytics: Sparkles

---

## 📐 **Grid System**

```css
/* Mobile First */
grid-cols-1

/* Tablet */
md:grid-cols-2

/* Desktop */
lg:grid-cols-4

/* Gap */
gap-6 (24px standard)
gap-4 (16px compact)
```

---

## 🎨 **Visual Hierarchy**

### **Importance Levels**

**Level 1 (Most Important)**
- text-2xl font-bold
- text-gray-900 dark:text-white
- bg-gray-900 dark:bg-white (for buttons)

**Level 2**
- text-lg font-semibold
- text-gray-700 dark:text-gray-300

**Level 3**
- text-sm font-medium
- text-gray-600 dark:text-gray-400

**Level 4 (Least Important)**
- text-xs font-normal
- text-gray-500 dark:text-gray-500

---

## ✨ **Key Principles**

1. **Whitespace is king** - Never crowd elements
2. **One accent at a time** - Use color sparingly
3. **Consistency** - Same pattern everywhere
4. **Clarity** - Function over decoration
5. **Subtlety** - Gentle transitions and effects
6. **Typography** - Let text breathe
7. **Precision** - Perfect alignment always

---

## 🚫 **What to Avoid**

❌ Multiple colors in one section
❌ Heavy gradients
❌ Drop shadows (except shadow-sm)
❌ Rounded corners > 16px
❌ Bright, saturated colors
❌ Decorative blur effects
❌ Excessive animations
❌ Icon buttons without text (except mobile)
❌ Colored backgrounds for cards
❌ Border thickness > 1px

---

## ✅ **What to Use**

✅ Generous padding and margins
✅ Subtle border-gray-200
✅ Clean sans-serif typography
✅ Gray-900 for primary actions
✅ White/Black high contrast
✅ Minimal rounded-lg corners
✅ Backdrop blur for overlays
✅ Single accent color (gray-900)
✅ Icons with text labels
✅ Consistent spacing scale

---

## 📱 **Responsive Breakpoints**

```css
sm:  640px  (Mobile landscape)
md:  768px  (Tablet)
lg:  1024px (Desktop)
xl:  1280px (Large desktop)
2xl: 1536px (Extra large)
```

---

## 🎯 **Component Checklist**

Every component should have:
- [ ] Consistent spacing (p-6, gap-6)
- [ ] Border: border-gray-200
- [ ] Rounded: rounded-2xl
- [ ] Dark mode support
- [ ] Minimal color (gray palette)
- [ ] Clean typography
- [ ] Proper hierarchy
- [ ] Smooth transitions
- [ ] Accessibility

---

## 🎨 **Perfect App Structure**

```
┌──────────────────────────────────────┐
│ Sidebar (240px)                      │
│ - Glassmorphic                       │
│ - Minimal icons                      │
│ - Clean typography                   │
└──────────────────────────────────────┘

┌──────────────────────────────────────┐
│ Header (Sticky, Blur)                │
│ - Title + Subtitle                   │
│ - Action button (gray-900)           │
└──────────────────────────────────────┘

┌──────────────────────────────────────┐
│ Content Area (max-w-7xl)             │
│                                      │
│ ┌────┐ ┌────┐ ┌────┐ ┌────┐        │
│ │Card│ │Card│ │Card│ │Card│        │
│ └────┘ └────┘ └────┘ └────┘        │
│                                      │
│ ┌──────────────┐ ┌──────────────┐  │
│ │  Chart 1     │ │  Chart 2     │  │
│ └──────────────┘ └──────────────┘  │
│                                      │
└──────────────────────────────────────┘
```

---

## 🎊 **Result**

An app that feels:
- **Premium** - Like a $100M product
- **Fast** - Instant, responsive
- **Clear** - Easy to understand
- **Professional** - Enterprise-ready
- **Beautiful** - Apple-level polish

**Less is more. Perfection is achieved when there is nothing left to remove.**
