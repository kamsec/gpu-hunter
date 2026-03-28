CREATE TABLE IF NOT EXISTS discord_notification_rules (
    id SERIAL PRIMARY KEY,
    user_id BIGINT,
    user_name VARCHAR(64),
    chip VARCHAR(16),
    brand VARCHAR(16),
    shop VARCHAR(16),
    price INTEGER,
    CONSTRAINT fk_chip
        FOREIGN KEY (chip)
        REFERENCES backend_product (chip),
    CONSTRAINT fk_brand
        FOREIGN KEY (brand)
        REFERENCES backend_brand (brand),
    CONSTRAINT fk_shop
        FOREIGN KEY (shop)
        REFERENCES backend_shop (shop),
    CONSTRAINT unique_rule
        UNIQUE NULLS NOT DISTINCT (user_id, chip, brand, shop, price)
);
