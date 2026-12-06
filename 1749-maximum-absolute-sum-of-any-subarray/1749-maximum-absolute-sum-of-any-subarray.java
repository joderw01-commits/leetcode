class Solution {
    public int maxAbsoluteSum(int[] nums) {
        int best = nums[0];
        int result = Math.abs(nums[0]);
        int worst = nums[0];
        for(int i =1;i<nums.length;i++){
            int v1 = nums[i];
            int v2 = nums[i]+best;
            int v3 = nums[i]+worst;

            int maxsum=Math.max(v1,Math.max(v2,v3));
            int minsum=Math.min(v1,Math.min(v2,v3));
            
            best = maxsum;
            worst = minsum;
            
            int max = Math.abs(maxsum);
            int min = Math.abs(minsum);
            result = Math.max(result,Math.max(max,min));

        }
        return result;
    }
}