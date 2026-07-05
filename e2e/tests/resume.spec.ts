import { test, expect } from "@playwright/test";
import path from "path";

test.describe("Resume Upload", () => {
  test.beforeEach(async ({ page }) => {
    // Register and login
    const email = `resume-${Date.now()}@test.com`;
    await page.goto("/auth/register");
    await page.fill("[name=email]", email);
    await page.fill("[name=username]", `resume-${Date.now()}`);
    await page.fill("[name=password]", "TestPass123!");
    await page.fill("[name=full_name]", "Resume User");
    await page.click("button[type=submit]");
    await page.waitForURL(/.*dashboard/);
  });

  test("should upload a resume file", async ({ page }) => {
    await page.goto("/resumes");
    await page.waitForLoadState("networkidle");

    // Create a test txt file
    const filePath = path.resolve(__dirname, "../fixtures/test_resume.txt");
    // Upload via file input
    const fileChooserPromise = page.waitForEvent("filechooser");
    await page.click("text=Upload Resume");
    const fileChooser = await fileChooserPromise;
    await fileChooser.setFiles([
      { name: "resume.txt", mimeType: "text/plain", buffer: Buffer.from("Software Engineer with 5 years experience in Python and React") },
    ]);
    await page.click("button[type=submit]");
    await expect(page.locator("text=resume.txt")).toBeVisible();
  });

  test("should show empty state when no resumes", async ({ page }) => {
    await page.goto("/resumes");
    await page.waitForLoadState("networkidle");
    await expect(page.locator("text=No resumes")).toBeVisible();
  });
});
