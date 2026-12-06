class Solution {
    public int maximumSum(int[] arr) {
        int nodelete = arr[0];
        int onedelete = Integer.MIN_VALUE;
        int result = arr[0];
        for(int i=1;i<arr.length;i++){
            int prevnodel=nodelete;
            int prevonedel=onedelete;
            nodelete = Math.max(arr[i], prevnodel + arr[i]);
            if(prevonedel==Integer.MIN_VALUE){
                onedelete=prevnodel;
            }
            else{
                onedelete=Math.max(prevnodel,prevonedel+arr[i]);
            }
            result=Math.max(result,Math.max(nodelete,onedelete));
        }
        return result;
    }
}