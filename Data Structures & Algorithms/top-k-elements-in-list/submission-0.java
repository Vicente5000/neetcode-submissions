class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        HashMap<Integer, Integer> map = new HashMap();

        int[] res = new int[k];

        for(int i = 0; i != nums.length; i ++){
            if(map.containsKey(nums[i])){
                map.put(nums[i], map.get(nums[i]) + 1);
            } else {
                map.put(nums[i], 0);
            }
        }

        PriorityQueue<Entry> pq = new PriorityQueue();

        for(Map.Entry<Integer, Integer> e : map.entrySet()){
            pq.add(new Entry(e.getKey(), e.getValue()));
        }

        for(int i = 0; i != k; i ++){
            res[i] = pq.poll().pos;
        }

        return res;
    }

    private class Entry implements Comparable<Entry>{
        public int pos;
        public int count;

        public Entry(int pos, int count){
            this.pos = pos;
            this.count = count;
        }
        @Override
        public int compareTo(Entry e){
            return e.count - this.count;
        }
    }

}
