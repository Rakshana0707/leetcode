class Solution {
    public int countPrimes(int n) {
        /*int count = 0;

        for(int i = 2; i < n; i++) {
            int flag = 0;

            for(int j = 2; j < i; j++) {
                if(i % j == 0) {
                    flag = 1;
                    break;
                }
            }

            if(flag == 0) {
                count++;
            }
        }

        return count;*/

        boolean prime[] = new boolean[n];

        for(int i = 2; i < n; i++) {
            prime[i] = true;
        }

        for(int i = 2; i * i < n; i++) {
            if(prime[i] == true) {
                for(int j = i * i; j < n; j = j + i) {
                    prime[j] = false;
                }
            }
        }

        int count = 0;

        for(int i = 2; i < n; i++) {
            if(prime[i] == true) {
                count++;
            }
        }

        return count;
    }
}