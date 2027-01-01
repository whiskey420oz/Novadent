import { mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { expect, test } from '@playwright/test';

test('homepage has the premium hero and no mobile overflow', async ({
  page,
}, testInfo) => {
  await page.goto('/');
  await expect(page).toHaveTitle(/NovaDent Labs/i);
  await expect(page.locator('.hero-home h1')).toContainText(
    'Digital Dental Laboratory',
  );
  await expect(page.locator('.hero-home')).toBeVisible();
  expect(
    await page.evaluate(() => document.documentElement.scrollWidth),
  ).toBeLessThanOrEqual(await page.evaluate(() => window.innerWidth));
  const screenshotDirectory = join(
    process.cwd(),
    'docs',
    'evidence',
    'responsive',
  );
  mkdirSync(screenshotDirectory, { recursive: true });
  await page.screenshot({
    path: join(screenshotDirectory, `${testInfo.project.name}.png`),
    fullPage: false,
  });
});

test('mobile navigation exposes and closes its state correctly', async ({
  page,
}) => {
  test.skip(
    test.info().project.use.viewport!.width > 767,
    'Mobile navigation is hidden on desktop layouts',
  );
  await page.goto('/');
  const menu = page.locator('.menu-toggle');
  const navigation = page.locator('#primary-navigation');

  await expect(menu).toHaveAttribute('aria-expanded', 'false');
  await menu.click();
  await expect(menu).toHaveAttribute('aria-expanded', 'true');
  await expect(navigation).toHaveAttribute('data-open', '');
  await page.keyboard.press('Escape');
  await expect(menu).toHaveAttribute('aria-expanded', 'false');
  await expect(navigation).not.toHaveAttribute('data-open');
});

test('representative directory route renders branded content', async ({
  page,
}) => {
  await page.goto('/products');
  await expect(page).toHaveTitle(/Dental Lab Services/i);
  await expect(page.locator('main')).toContainText('Find the right solution');
  await expect(
    page.locator('a[href="/products/zirconia"]').first(),
  ).toBeVisible();
});
