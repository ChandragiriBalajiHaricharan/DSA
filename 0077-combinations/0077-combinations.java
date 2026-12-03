class Solution {
    public void backtrack(List<Integer>l,int f,int n,int k,List<List<Integer>>result){
        if(l.size()==k){
            result.add(new ArrayList<>(l));
            return;
        }
        for(int i = f;i<=n;i++){
            l.add(i);
            backtrack(l,i+1,n,k,result);
            l.remove(l.size()-1);
        }
    }
    public List<List<Integer>> combine(int n, int k) {
        List<List<Integer>> result = new ArrayList<>();
        List<Integer> l =new ArrayList<Integer>();
        backtrack(l,1,n,k,result);
        return result;
    }
}