
# Part B — Where the Orders Are: Findings

## 1. Cuisine performance: total orders vs mean orders

North Indian leads in total monthly orders with 97,609 orders.
Biryani leads in mean monthly orders per restaurant with 590.3534.

These rankings differ because total orders are influenced by both the
number of restaurants and their average order volume. North Indian has
192 restaurants, compared with 116 Biryani restaurants. Therefore,
North Indian generates more orders overall, while the average Biryani
restaurant receives more orders.

## 2. Price-tier and cuisine-price performance

The Mid price tier leads in mean monthly orders per restaurant at
433.1409, followed by Budget at 361.4941, Premium at 325.3695,
and Luxe at 172.4222.

The best cuisine-price combination is Biryani | Mid, with 81
restaurants and mean monthly orders of 627.2469.

This indicates that the Mid tier and Biryani | Mid combination
perform strongly in this dataset. However, these are descriptive
associations and do not establish that price causes higher orders.

## 3. Test 1: Premium vs Mid

Claim: Premium restaurants are where the volume is.

Null hypothesis (H0): The mean monthly orders of Premium restaurants
are greater than or equal to the mean monthly orders of Mid restaurants.

Alternative hypothesis (H1): The mean monthly orders of Premium
restaurants are lower than the mean monthly orders of Mid restaurants.

The Premium mean is 325.3695, while the Mid mean is 433.1409.
The one-tailed p-value is 5.10599683687728e-11.

At a significance level of alpha = 0.05, we reject H0 because the
p-value is below 0.05.

There is statistically significant evidence that Premium restaurants
receive fewer monthly orders on average than Mid restaurants.
Therefore, the claim that Premium restaurants are where the volume
is is not supported by this test.

A Type I error would mean rejecting H0 when it is actually true.
In this context, it would mean concluding that Premium restaurants
receive fewer orders on average than Mid restaurants when this is
not actually the case.

## 4. Test 2: Pizza vs Mughlai

Claim: Pizza and Mughlai are equally popular.

Null hypothesis (H0): The mean monthly orders of Pizza restaurants
are greater than or equal to the mean monthly orders of Mughlai
restaurants.

Alternative hypothesis (H1): The mean monthly orders of Pizza
restaurants are lower than the mean monthly orders of Mughlai
restaurants.

The Pizza mean is 332.1134, while the Mughlai mean is 332.2267.
The one-tailed p-value is 0.497902295709138.

At alpha = 0.05, we do not reject H0 because the p-value is greater
than 0.05.

There is insufficient statistical evidence to conclude that Pizza
restaurants receive fewer orders on average than Mughlai restaurants.

Failing to reject H0 does not prove that Pizza performs at least as
well as Mughlai. It also does not prove that the two cuisines have
equal popularity. The test only indicates that the available data
does not provide sufficient evidence for the specified alternative
hypothesis.

A Type II error would mean failing to reject H0 when H0 is actually
false. In this context, it could mean failing to detect that Pizza
restaurants actually receive fewer orders on average than Mughlai
restaurants.

## 5. Lurking variable and correlation versus causation

Restaurant location and visibility could be a lurking variable.
For example, restaurants in high-demand areas or locations with
better platform visibility may receive more orders regardless of
their price tier.

Such factors could help explain why the Mid tier has higher mean
orders than Premium or Luxe in this dataset.

Therefore, the observed relationship between price tier and order
volume does not establish that lower prices cause higher orders.
Other factors may influence both pricing and customer demand.
