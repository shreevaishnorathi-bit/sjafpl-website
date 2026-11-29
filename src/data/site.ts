// Single source of truth for company facts. Everything here is taken from the
// approved SJA brochure (Nov 2026) or confirmed by the client in writing.

// Pre-launch: the site is public but unlisted (search engines told not to index it).
// At launch, set to false and remove the X-Robots-Tag header in netlify.toml.
export const UNLISTED = true;

export const company = {
  legalName: 'Shree Jai Ambe FlexiPack Pvt Ltd',
  shortName: 'SJA',
  tagline: 'Holds more. Wastes less.',
  established: 2025,
  email: 'mailbox.shreejaiambe@gmail.com',
  address: {
    lines: [
      'Ground Floor, Plot No 21, Survey No 320,',
      'Laxmi Industrial Park, Bhilad Nargol Road,',
      'Talav Faliyu, Saronda, Umbergaon,',
      'District Valsad, Gujarat 396135, India',
    ],
    street: 'Ground Floor, Plot No 21, Survey No 320, Laxmi Industrial Park, Bhilad Nargol Road, Talav Faliyu, Saronda',
    locality: 'Umbergaon',
    region: 'Gujarat',
    postalCode: '396135',
    country: 'IN',
  },
  office: {
    lines: [
      '2nd Floor, M-Space,',
      'Next to Meenatai Thackeray Blood Bank,',
      'Sitaram Patkar Road, Goregaon West,',
      'Mumbai, Maharashtra 400104, India',
    ],
    street: '2nd Floor, M-Space, Next to Meenatai Thackeray Blood Bank, Sitaram Patkar Road, Goregaon West',
    locality: 'Mumbai',
    region: 'Maharashtra',
    postalCode: '400104',
    country: 'IN',
    mapQuery: 'M-Space, Sitaram Patkar Road, Goregaon West, Mumbai, Maharashtra 400104',
  },
  plantMapQuery: 'Laxmi Industrial Park, Bhilad Nargol Road, Saronda, Umbergaon, Gujarat 396135',
  markets: ['India', 'GCC', 'Africa', 'Europe & UK', 'Asia'],
  industries: ['Logistics', 'Warehousing', 'Manufacturing', 'E-commerce & retail', 'Food & FMCG', 'Export'],
  pastExports: ['Malaysia', 'Thailand', 'the Philippines'],
};

export const contacts = [
  { name: 'Mr. Sumeet Sharma', display: '+91 91674 68328', tel: '+919167468328', wa: '919167468328' },
  { name: 'Mr. Tejas Vyas', display: '+91 81088 64704', tel: '+918108864704', wa: '918108864704' },
];

export const keyFacts = [
  { value: '280 t', label: 'monthly output' },
  { value: '2000 mm', label: 'max. film width' },
  { value: '3 & 5', label: 'layer cast co-extrusion' },
  { value: '9–50 µm', label: 'thickness range' },
  { value: 'In-house', label: 'testing lab' },
  { value: 'GPCB EPR', label: 'registered' },
];

export type Product = {
  slug: string;
  name: string;
  short: string;
  description: string;
  points?: string[];
  specify?: string;
  image?: string;
  alt?: string;
};

export const products: Product[] = [
  {
    slug: 'hand-stretch-film',
    name: 'Hand Stretch Film',
    short: 'Manual wrapping at low to medium volumes.',
    description: 'For manual pallet and carton wrapping, from warehouse dispatch to small-batch logistics.',
    points: [
      'Cast clarity keeps contents and barcodes visible',
      'Cling on one or both sides',
      'Rewound in-house to the width, length and core you need',
    ],
    specify: 'Thickness · Width · Roll length · Core (1″–3″) · Cling side · Colour',
    image: 'hand',
    alt: 'Two clear hand stretch film rolls on cardboard cores',
  },
  {
    slug: 'machine-stretch-film',
    name: 'Machine Stretch Film',
    short: 'For semi- and fully automatic wrappers.',
    description: 'For semi-automatic and fully automatic stretch wrappers, including turntable and rotary-arm machines.',
    points: [
      'Grades across our 80–500% stretch range: tell us your wrapper and load',
      '3- or 5-layer construction',
      'Wound automatically for an even roll build',
    ],
    image: 'machine',
    alt: 'Clear machine stretch film roll standing upright',
  },
  {
    slug: 'jumbo-master-rolls',
    name: 'Jumbo & Master Rolls',
    short: 'Base film for converters.',
    description: 'For converters, rewinders and distributors who make their own hand or machine rolls.',
    points: [
      'Widths up to 2000 mm',
      '9–50 µm',
      'Cast film, cling on one or both sides',
      'Can also be slit and rewound into finished rolls',
    ],
    image: 'jumbo',
    alt: 'Wide jumbo master roll of clear cast stretch film',
  },
  {
    slug: 'pre-stretched-film',
    name: 'Pre-Stretched Film',
    short: 'Lighter to handle, easier to apply.',
    description: 'Stretched during manufacture, so it goes on with less effort. Suited to light and medium loads wrapped by hand.',
    image: 'prestretched',
    alt: 'Slim roll of clear pre-stretched film',
  },
  {
    slug: 'high-performance-film',
    name: 'High-Performance Film',
    short: 'Higher puncture strength for demanding loads.',
    description: 'Higher puncture strength for heavy, irregular or sharp-edged loads such as building materials, metal parts and heavy cartons.',
    image: 'highperformance',
    alt: 'Clear high-performance stretch film roll',
  },
  {
    slug: 'coloured-film',
    name: 'Coloured Film',
    short: 'Colour-coding or concealing contents.',
    description: 'Black, white, blue, green and yellow. Colour-code shipments, or use opaque black or white to conceal contents. Minimum order 5 tonnes.',
    image: 'coloured',
    alt: 'Black, white, blue, green and yellow stretch film rolls in a row',
  },
  {
    slug: 'uv-resistant-film',
    name: 'UV-Resistant Film',
    short: '3–12 months for outdoor storage.',
    description: 'UV-stabilised for outdoor yard storage, with 3–12 months of protection to your requirement.',
    image: 'uv',
    alt: 'Pallet load wrapped in black UV-resistant stretch film',
  },
  {
    slug: 'pe-cling-film',
    name: 'PE Cling Film for Food Wrapping',
    short: 'For food wrapping.',
    description: 'Thin, clear polyethylene cling film for wrapping food items. Clings to itself without adhesive and keeps products visible. Typical uses: fresh produce, bakery and catering.',
    image: 'cling',
    alt: 'Narrow roll of clear PE cling film',
  },
  {
    slug: 'custom-solutions',
    name: 'Custom Solutions',
    short: 'Your width, length, core and cling.',
    description: 'Made to your size: any width from 50 to 2000 mm, with the length, core and cling you specify. Master rolls or ready-to-use rolls.',
  },
];

// Options for the enquiry form's "Type of Film" field.
export const filmOptions = [
  ...products.filter((p) => p.slug !== 'custom-solutions').map((p) => ({ value: p.slug, label: p.name })),
  { value: 'custom-not-sure', label: 'Custom / Not sure' },
];

export const specTable: [string, string][] = [
  ['Material', 'LLDPE'],
  ['Process', '3- and 5-layer cast co-extrusion'],
  ['Thickness', '9–50 µm'],
  ['Width', '50–2000 mm'],
  ['Roll length', '500–5000 m'],
  ['Core', '1″–3″ (25–76 mm)'],
  ['Stretch', '80–500% (grade-dependent)'],
  ['Cling', 'One side or both sides'],
  ['Colours', 'Transparent, black, white, blue, green, yellow'],
  ['UV stabilisation', '3–12 months'],
  ['Packing', 'To customer requirement'],
  ['Coloured film MOQ', '5 tonnes'],
];

// "Which film do I need?" — built only from brochure descriptions.
export const selector: [string, string, string][] = [
  ['Wrapping by hand at low to medium volumes', 'Hand Stretch Film', 'hand-stretch-film'],
  ['Using a semi- or fully automatic wrapper', 'Machine Stretch Film', 'machine-stretch-film'],
  ['Light or medium loads, and easier hand application', 'Pre-Stretched Film', 'pre-stretched-film'],
  ['Heavy, irregular or sharp-edged loads', 'High-Performance Film', 'high-performance-film'],
  ['Colour-coding shipments or concealing contents', 'Coloured Film', 'coloured-film'],
  ['Outdoor yard storage', 'UV-Resistant Film', 'uv-resistant-film'],
  ['Making your own hand or machine rolls', 'Jumbo & Master Rolls', 'jumbo-master-rolls'],
  ['Wrapping food items', 'PE Cling Film for Food Wrapping', 'pe-cling-film'],
  ['None of these, or a specific size', 'Custom Solutions', 'custom-not-sure'],
];

export const process = [
  ['Extrude', 'LLDPE co-extruded in 3 or 5 layers'],
  ['Cast & chill', 'Film cast on chill rolls for clarity and an even gauge'],
  ['Wind', 'Master rolls wound automatically'],
  ['Slit & rewind', 'Cut to your width, length and core'],
  ['Test', 'In-house lab checks'],
  ['Pack', 'To your requirement'],
];

export const labTests = [
  ['Thickness gauge', 'Thickness'],
  ['UTM', 'Tensile strength & elongation'],
  ['COF tester', 'Cling & slip'],
  ['Dart impact tester', 'Impact resistance'],
];
