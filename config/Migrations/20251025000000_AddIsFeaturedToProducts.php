<?php
declare(strict_types=1);

use Migrations\BaseMigration;

/**
 * Adds the "featured product" flag used by the home page and the admin product list.
 */
class AddIsFeaturedToProducts extends BaseMigration
{
    public function up(): void
    {
        $table = $this->table('products');
        if (!$table->hasColumn('is_featured')) {
            $table->addColumn('is_featured', 'boolean', [
                'default' => false,
                'null' => false,
                'after' => 'description',
            ])->update();
        }
    }

    public function down(): void
    {
        $table = $this->table('products');
        if ($table->hasColumn('is_featured')) {
            $table->removeColumn('is_featured')->update();
        }
    }
}
