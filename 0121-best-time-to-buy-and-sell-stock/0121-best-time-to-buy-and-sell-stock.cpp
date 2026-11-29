class Solution {
public:
    int maxProfit(vector<int>& prices) {
        int n = prices.size();
        int maxProfit = 0;
        int minPrice = prices[0];

        for(int i = 0; i<n; i++){
            int profit = prices[i] - minPrice;
            minPrice = min(minPrice, prices[i]);

            maxProfit = max(maxProfit,profit);
        }
        return maxProfit;
        
    }
};