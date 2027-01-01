import manifest from '../../docs/public-asset-manifest.json';

const byUrl = new Map(manifest.assets.map((asset) => [asset.url, asset]));
const asset = (url: string) => byUrl.get(url)?.file ?? '';

export const referenceAssets = {
  scanner: asset(
    'https://novadentlabs.ph/images/nd-scanner-image-main-e58c3c.webp',
  ),
  implant: asset(
    'https://novadentlabs.ph/images/nd-novadent-labs-implants-0e1818.webp',
  ),
  abstract: asset('https://novadentlabs.ph/images/bg-20element.webp'),
  process: asset('https://novadentlabs.ph/images/img-2036.webp'),
  framework: asset('https://novadentlabs.ph/images/img-2037.webp'),
  restoration: asset('https://novadentlabs.ph/images/img-2010.webp'),
  appliance: asset('https://novadentlabs.ph/images/img-2011.webp'),
  removable: asset('https://novadentlabs.ph/images/img-2012.webp'),
  logoAidite: asset('https://novadentlabs.ph/images/logo-2001.webp'),
  logoKeystone: asset('https://novadentlabs.ph/images/logo-2002.webp'),
  logoAsiga: asset('https://novadentlabs.ph/images/logo-2003.webp'),
  logoDentsply: asset('https://novadentlabs.ph/images/logo-2004.webp'),
  logoNoritake: asset('https://novadentlabs.ph/images/logo-2005.webp'),
  partner: asset('https://novadentlabs.ph/images/logo-2001.webp'),
};
