import { test, expect } from "@playwright/test";

test.describe("Authentication", () => {
  test("should redirect unauthenticated user to login", async ({ page }) => {
    await page.goto("/dashboard");
    await expect(page).toHaveURL(/.*auth\/login/);
  });

  test("should register a new user", async ({ page }) => {
    await page.goto("/auth/register");
    await page.fill("[name=email]", `e2e-${Date.now()}@test.com`);
    await page.fill("[name=username]", `user-${Date.now()}`);
    await page.fill("[name=password]", "TestPass123!");
    await page.fill("[name=full_name]", "E2E User");
    await page.click("button[type=submit]");
    await expect(page).toHaveURL(/.*dashboard/);
  });

  test("should login and show dashboard", async ({ page }) => {
    // First register
    const email = `login-${Date.now()}@test.com`;
    await page.goto("/auth/register");
    await page.fill("[name=email]", email);
    await page.fill("[name=username]", `user-${Date.now()}`);
    await page.fill("[name=password]", "TestPass123!");
    await page.fill("[name=full_name]", "Login User");
    await page.click("button[type=submit]");
    await expect(page).toHaveURL(/.*dashboard/);

    // Logout
    await page.click("text=Sign Out");
    await expect(page).toHaveURL(/.*auth\/login/);

    // Login again
    await page.fill("[name=email]", email);
    await page.fill("[name=password]", "TestPass123!");
    await page.click("button[type=submit]");
    await expect(page).toHaveURL(/.*dashboard/);
    await expect(page.locator("text=Dashboard")).toBeVisible();
  });
});
