class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int i=0,j=nums.size()-1,sums=0;
        while(i<j){
            sums=nums[i]+nums[j];
            if(sums>target)j--;
            else if(sums<target)i++;
            else return {i+1,j+1};
        }
        return {};
    }
};