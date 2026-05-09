import { expect, test } from "@playwright/test";

test("renders the MarketMind AI shell", async ({ page }) => {
  await page.goto("/");

  await expect(page.getByRole("link", { name: "MarketMind AI home" })).toBeVisible();
  await expect(page.getByRole("heading", { name: "MarketMind AI" })).toBeVisible();
});
