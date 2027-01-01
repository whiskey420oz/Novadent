export type RouteKind =
  | 'overview'
  | 'service'
  | 'product'
  | 'support'
  | 'company'
  | 'legal'
  | 'content';

export interface RouteDefinition {
  path: string;
  label: string;
  title: string;
  description: string;
  kind: RouteKind;
}

export const primaryNavigation = [
  { label: 'Services', href: '/products' },
  { label: 'About', href: '/about-us' },
  { label: 'Resources', href: '/support' },
];

const route = (
  path: string,
  label: string,
  title: string,
  kind: RouteKind,
  description = 'Content pending owner approval.',
) => ({
  path,
  label,
  title,
  description,
  kind,
});

export const routeManifest: RouteDefinition[] = [
  route('/products', 'Services', 'Dental laboratory services', 'overview'),
  route(
    '/dental-lab-philippines',
    'Dental Lab Philippines',
    'Dental laboratory services across the Philippines',
    'overview',
  ),
  route(
    '/for-dentists',
    'For Dentists',
    'Dental laboratory support for practices',
    'company',
  ),
  route(
    '/for-dental-specialists',
    'For Dental Specialists',
    'Dental laboratory support for specialists',
    'company',
  ),
  route(
    '/intraoral-scanners',
    'Special Offers',
    'Intraoral scanner offer',
    'content',
  ),
  route(
    '/intraoral-scanner-comparison',
    'Scanner Comparison',
    'Intraoral scanner comparison',
    'content',
  ),
  route(
    '/services/fixed-prosthetics',
    'Fixed Prosthetics',
    'Fixed prosthetics',
    'service',
  ),
  route(
    '/services/removable-prosthetics',
    'Removable Prosthetics',
    'Removable prosthetics',
    'service',
  ),
  route('/services/implants', 'Implants', 'Implant restorations', 'service'),
  route(
    '/services/dental-appliances',
    'Appliances',
    'Dental appliances',
    'service',
  ),
  route(
    '/services/soma-appliance-flagship-product',
    'SOMA Appliance',
    'SOMA appliance',
    'service',
  ),
  route('/products/zirconia', 'Zirconia', 'Zirconia restorations', 'product'),
  route('/products/ips-emax', 'IPS e.max', 'IPS e.max restorations', 'product'),
  route(
    '/products/metal-restorations',
    'Metal Restorations',
    'Metal restorations',
    'product',
  ),
  route(
    '/products/porcelain-fused-to-zirconia-pfz',
    'PFZ',
    'Porcelain fused to zirconia',
    'product',
  ),
  route(
    '/products/porcelain-fused-to-metal-pfm',
    'PFM',
    'Porcelain fused to metal',
    'product',
  ),
  route(
    '/products/acrylic-dentures',
    'Acrylic Dentures',
    'Acrylic dentures',
    'product',
  ),
  route(
    '/products/cobalt-chrome-framework-cocr',
    'CoCr Framework',
    'Cobalt chrome frameworks',
    'product',
  ),
  route(
    '/products/valplast-flexible-partial-denture',
    'Valplast',
    'Valplast flexible partial dentures',
    'product',
  ),
  route(
    '/products/custom-trays',
    'Custom Trays',
    'Custom impression trays',
    'product',
  ),
  route(
    '/products/bar-with-locators',
    'Bars with Locators',
    'Bars with locator attachments',
    'product',
  ),
  route(
    '/products/surgical-guide',
    'Surgical Guides',
    'Digital surgical guides',
    'product',
  ),
  route('/products/all-on-x', 'All-on-X', 'All-on-X restorations', 'product'),
  route(
    '/products/implant-bundle',
    'Implant Bundle',
    'Implant restoration bundle',
    'product',
  ),
  route(
    '/products/toronto-bridge',
    'Toronto Bridge',
    'Toronto bridge restorations',
    'product',
  ),
  route(
    '/products/customised-abutments',
    'Custom Abutments',
    'Customized implant abutments',
    'product',
  ),
  route(
    '/products/bleaching-trays',
    'Bleaching Trays',
    'Custom bleaching trays',
    'product',
  ),
  route(
    '/products/expansion-device',
    'Expansion Device',
    'Orthodontic expansion devices',
    'product',
  ),
  route(
    '/products/hard-soft-night-guard',
    'Night Guards',
    'Hard and soft night guards',
    'product',
  ),
  route(
    '/products/orthodontic-retainer',
    'Retainers',
    'Orthodontic retainers',
    'product',
  ),
  route(
    '/products/pmma-snap-on-smile',
    'PMMA Snap-On Smile',
    'PMMA Snap-On Smile',
    'product',
  ),
  route(
    '/products/space-maintainer',
    'Space Maintainers',
    'Space maintainers',
    'product',
  ),
  route('/about-us', 'About Us', 'About NovaDent Labs Philippines', 'company'),
  route(
    '/testimonials-case-studies',
    'Testimonials',
    'Testimonials and case studies',
    'company',
  ),
  route(
    '/certifications-compliance',
    'Certifications',
    'Certifications and compliance',
    'company',
  ),
  route('/contact', 'Contact', 'Contact NovaDent Labs Philippines', 'support'),
  route('/contact/pickup', 'Book a Pickup', 'Book a pickup', 'support'),
  route('/contact/rx', 'Submit a Case', 'Submit a case', 'support'),
  route('/support', 'Support', 'Support resources', 'support'),
  route('/support/faq', 'FAQs', 'Frequently asked questions', 'support'),
  route(
    '/support/turnaround-times',
    'Turnaround Time',
    'Turnaround times',
    'support',
  ),
  route(
    '/support/delivery-shipping',
    'Delivery and Shipping',
    'Delivery and shipping',
    'support',
  ),
  route(
    '/scanner-connection',
    'Scanner Connection',
    'Connect an intraoral scanner',
    'support',
  ),
  route('/blogs', 'Blogs', 'Dental laboratory insights', 'content'),
  route(
    '/warranty-product-policy',
    'Warranty',
    'Warranty and product policy',
    'legal',
  ),
  route('/privacy-policy', 'Privacy Policy', 'Privacy policy', 'legal'),
  route(
    '/intraoral-scanner-offer-terms',
    'Offer Terms',
    'Intraoral scanner offer terms',
    'legal',
  ),
];

export const getRoute = (path: string) =>
  routeManifest.find((item) => item.path === path);
