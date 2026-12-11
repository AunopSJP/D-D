import { ApplicationConfig, provideBrowserGlobalErrorListeners } from '@angular/core';
import { provideHttpClient, withFetch } from '@angular/common/http';
import { provideIcons } from '@ng-icons/core';
import {
  lucideBookOpen, lucideChartBar, lucideCloud, lucideCloudOff, lucideCoffee, lucideDices, lucideHeart,
  lucideHeartCrack, lucideLoader, lucideMinus, lucideMoon, lucideMusic, lucidePlus, lucideRotateCcw, lucideSearch,
  lucideShield, lucideSparkles, lucideStar, lucideSun, lucideSwords, lucideVolume2, lucideVolumeX, lucideWand,
  lucideX, lucideZap, lucideSkull, lucideBackpack, lucideCoins, lucideKeyboard, lucideChevronUp, lucideChevronDown,
  lucideFootprints, lucideBrain, lucideFlame,
} from '@ng-icons/lucide';

export const appConfig: ApplicationConfig = {
  providers: [
    provideBrowserGlobalErrorListeners(),
    provideHttpClient(withFetch()),
    provideIcons({
      lucideBookOpen, lucideChartBar, lucideCloud, lucideCloudOff, lucideCoffee, lucideDices, lucideHeart,
      lucideHeartCrack, lucideLoader, lucideMinus, lucideMoon, lucideMusic, lucidePlus, lucideRotateCcw, lucideSearch,
      lucideShield, lucideSparkles, lucideStar, lucideSun, lucideSwords, lucideVolume2, lucideVolumeX, lucideWand,
      lucideX, lucideZap, lucideSkull, lucideBackpack, lucideCoins, lucideKeyboard, lucideChevronUp, lucideChevronDown,
      lucideFootprints, lucideBrain, lucideFlame,
    }),
  ],
};
