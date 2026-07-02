OOP-Based Shopping Cart Simulation

Bu proje, Python programlama dili ve Nesne Yönelimli Programlama (OOP) prensipleri kullanılarak geliştirilmiş, komut satırı (CLI) üzerinden çalışan dinamik bir alışveriş sepeti simülasyonudur.

Özellikler

*   **Ürün Listeleme (Product Listing):** Mevcut tüm ürünleri ID, isim, fiyat ve güncel stok bilgileriyle görüntüler.
*   **Akıllı Stok Yönetimi (Smart Stock Management):** Sepete ürün ekledikçe mağaza stoğu otomatik düşer. Sepetten ürün çıkarıldığında veya adet azaltıldığında stoklar mağazaya geri iade edilir.
*   **Gelişmiş Sepet İşlemleri (Advanced Cart Actions):** Sepetteki ürünlerin adet bazlı azaltılmasına veya tamamen silinmesine imkan tanır.
*   **Kapsülleme (Encapsulation):** Ürün stokları (`__stock`) gizli öznitelik olarak tutulur ve sadece güvenli metodlar (`get_stock`, `update_stock`) üzerinden değiştirilebilir.
*   **Hata Yönetimi (Error Handling):** Sayısal olmayan hatalı girdiler (`ValueError`) ve yetersiz stok durumları güvenli bir şekilde kontrol edilir.
