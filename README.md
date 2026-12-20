# Aylid Saudi Business Toolkit

Check a quote in English or Arabic, directly in your browser. Download index.html and open it locally. No build, account or server is needed. Choose العربية to switch languages without losing your figures.

افتح ملف index.html في المتصفح واختر العربية. يمكنك حساب الضريبة وهامش الربح والخصم ونسخ النتائج أو طباعتها. تعمل الحاسبات على جهازك دون إرسال الأرقام إلى خادم.

## Try these examples

| Tool | Enter | Expected result |
| --- | --- | --- |
| Add VAT | SAR 1,000 at 15% | SAR 1,150 total |
| Extract VAT | SAR 1,150 at 15% | SAR 1,000 net and SAR 150 VAT |
| Profit margin | Cost 800 and selling price 1,000 | SAR 200 gross profit, 20% margin, 25% markup |
| Discount | List price 1,000, discount 10%, VAT 15% | SAR 900 net and SAR 1,035 total |

Enter up to two decimal places. The app rounds discounts and tax to the nearest halala, half up. Extraction rounds the net price and assigns the remainder to VAT. Gross margin divides profit by selling price. Markup divides it by cost. A dash indicates division by zero.

Use Copy summary to share figures or Print / PDF to open the print dialog. Check the selected calculation before sharing, particularly cost information. Refresh to restore the examples.

These are single-amount estimates. Check the applicable rate with [ZATCA](https://zatca.gov.sa/en/RulesRegulations/VAT/Pages/About-Vat.aspx). The app does not classify supplies or issue tax invoices.

## Contribute

Report an issue with sample numbers, language, browser, expected result and actual result. Use fictional data. For changes, edit index.html, add a regression case and submit a pull request. Test both languages.

Run the math tests with Node.js using `node test.cjs`. For optional browser checks, install Python 3 and run these commands in a virtual environment.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

## Publish a fork

Create an empty GitHub repository, for example aylid-saudi-business-toolkit. Upload the extracted files together at the root and commit. Verify that the README renders and that the downloaded HTML works. For a hosted demo, enable GitHub Pages from the main branch root. Review the license and branding before public release.

## License

MIT. See LICENSE.
