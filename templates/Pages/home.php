<?php
/**
 * @var \App\View\AppView $this
 */
$this->setLayout('frontend');
$this->assign('title', 'Home');
?>

<header class="masthead">
    <div class="container px-4 px-lg-5 d-flex h-100 align-items-center justify-content-center">
        <div class="d-flex justify-content-center">
            <div class="text-center">
                <h1 class="mx-auto my-0 text-uppercase"><?= $this->ContentBlock->text('home_hero_title') ?></h1>
                <h2 class="text-white-50 mx-auto mt-2 mb-5"><?= $this->ContentBlock->text('home_hero_subtitle') ?></h2>
                <a class="btn btn-primary" href="<?= $this->Url->Build(['controller' => 'Shop', 'action' => 'index']) ?>"><?= $this->ContentBlock->text('home_hero_call_to_action') ?></a>
            </div>
        </div>
    </div>
</header>
<!-- Featured product -->
<section class="about-section featured-section" id="about">
    <div class="container px-4 px-lg-5">
        <div class="row justify-content-center text-center mb-4 mb-lg-5">
            <div class="col-lg-8">
                <h2 class="text-white mb-3"><?= $this->ContentBlock->text('home_promo_heading') ?></h2>
                <p class="text-white-50 mb-0"><?= $this->ContentBlock->text('home_promo_desc') ?></p>
            </div>
        </div>

        <?php if (!empty($featuredProduct)): ?>
            <?php
            $featuredImage = !empty($featuredProduct->product_images[0])
                ? $this->Url->image('products/' . $featuredProduct->product_images[0]->image_file)
                : $this->Url->build('/assets/img/featureddefault.png');
            $featuredUrl = $this->Url->build(['controller' => 'Shop', 'action' => 'view', $featuredProduct->id]);
            $prices = [];
            foreach ($featuredProduct->product_variants ?? [] as $variant) {
                if ($variant->price !== null) {
                    $prices[] = (float)$variant->price;
                }
            }
            $coffee = $featuredProduct->product_coffee ?? null;
            $details = array_filter([
                $coffee->origin_country ?? null,
                $coffee->processing_method ?? null,
                !empty($coffee->roast_level) ? __('Roast {0}/9', $coffee->roast_level) : null,
                $coffee->brew_type ?? null,
            ]);
            ?>
            <article class="featured-card">
                <a class="featured-media" href="<?= h($featuredUrl) ?>">
                    <img src="<?= h($featuredImage) ?>" alt="<?= h($featuredProduct->name) ?>" loading="lazy">
                </a>
                <div class="featured-body">
                    <span class="featured-eyebrow"><?= __('Featured') ?><?= $featuredProduct->category ? ' &middot; ' . h($featuredProduct->category) : '' ?></span>
                    <h3 class="featured-title"><?= h($featuredProduct->name) ?></h3>
                    <?php if ($details): ?>
                        <ul class="featured-details">
                            <?php foreach ($details as $detail): ?>
                                <li><?= h($detail) ?></li>
                            <?php endforeach; ?>
                        </ul>
                    <?php endif; ?>
                    <p class="featured-desc"><?= h($featuredProduct->description) ?></p>
                    <?php if ($prices): ?>
                        <p class="featured-price">
                            <?= count(array_unique($prices)) > 1 ? __('From') . ' ' : '' ?>$<?= number_format(min($prices), 2) ?>
                        </p>
                    <?php endif; ?>
                    <div class="featured-actions">
                        <a class="btn btn-primary" href="<?= h($featuredUrl) ?>"><?= $this->ContentBlock->text('home_promo_call_to_action') ?></a>
                        <a class="btn btn-outline-light" href="<?= $this->Url->build(['controller' => 'Shop', 'action' => 'index']) ?>"><?= __('Browse the shop') ?></a>
                    </div>
                </div>
            </article>
        <?php endif; ?>
    </div>
</section>

<!-- Stories -->
<section class="projects-section" id="projects">
    <div class="container px-4 px-lg-5">
        <?php foreach ([1, 2, 3] as $i): ?>
            <div class="row gx-0 story-row<?= $i % 2 === 0 ? ' story-row-reverse' : '' ?>">
                <div class="col-lg-6 story-media">
                    <?= $this->ContentBlock->image('home_p' . $i . '_image', ['class' => 'story-img']) ?>
                </div>
                <div class="col-lg-6 story-text">
                    <div>
                        <h4 class="text-white"><?= $this->ContentBlock->text('home_p' . $i . '_heading') ?></h4>
                        <p class="mb-0 text-white-50"><?= $this->ContentBlock->text('home_p' . $i . '_desc') ?></p>
                    </div>
                </div>
            </div>
        <?php endforeach; ?>
    </div>
</section>
<?php
$contactSent = (bool)($this->getRequest()->getQuery('contact_sent'));
?>

<!-- Contact Sent Modal -->
<div class="modal fade" id="contactSentModal" tabindex="-1" aria-hidden="true">
    <div class="modal-dialog modal-dialog-centered">
        <div class="modal-content rounded-3">
            <div class="modal-header">
                <h5 class="modal-title"><?= __('Message sent') ?></h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="<?= __('Close') ?>"></button>
            </div>
            <div class="modal-body">
                <?= $this->Flash->render('contact') ?: '<p>' . __('Thanks! We’ll get back to you soon.') . '</p>' ?>
            </div>
            <div class="modal-footer">
                <button type="button" class="btn btn-primary" data-bs-dismiss="modal"><?= __('OK') ?></button>
            </div>
        </div>
    </div>
</div>

<?php if ($contactSent): ?>
    <script>
        document.addEventListener('DOMContentLoaded', function () {
            var el = document.getElementById('contactSentModal');
            if (el && window.bootstrap && bootstrap.Modal) {
                new bootstrap.Modal(el).show();
            }
        });
    </script>
<?php endif; ?>
