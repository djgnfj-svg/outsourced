<?php

namespace App\Controllers;

class Schedule extends BaseController
{
    public function getLogCnt()
    {
        $user_list = $this->db->table("tb_user")
            ->where(["admin_yn" => 'n'])
            ->whereIn("status", ['normal', 'block'])->get()->getResult();

        foreach ($user_list as $user) {
            //todo YJ: get instagram count, blog count
            $temp_instagram_count = empty($user->instagram_id) ? 0 : $this->getInstaCount($user->instagram_id);
//            $temp_instagram_count = 0;
            $temp_blog_count = empty($user->naver_id) ? 0 : $this->getBlogCount($user->naver_id);

            $log = $this->db->table("tb_log")->where(["user_uid" => $user->uid])->like("reg_dt", date("Y-m-d"))->get()->getFirstRow();
            $blog_cnt = $temp_blog_count - $user->total_blog_cnt;
            if ($blog_cnt < 0) {
                $blog_cnt = 0;
            }
            $instagram_cnt = $temp_instagram_count - $user->total_instagram_cnt;
            if ($instagram_cnt < 0) {
                $instagram_cnt = 0;
            }
            if (empty($log)) {
                $this->db->table("tb_log")
                    ->insert([
                        "user_uid" => $user->uid,
                        "instagram_cnt" => $instagram_cnt,
                        "blog_cnt" => $blog_cnt,
                    ]);
            } else {
                $this->db->table("tb_log")
                    ->set([
                        "user_uid" => $user->uid,
                        "instagram_cnt" => $instagram_cnt,
                        "blog_cnt" => $blog_cnt,
                    ])
                    ->where(["user_uid" => $user->uid])->like("reg_dt", date("Y-m-d"))
                    ->update();
            }

            $this->db->table("tb_user")
                ->set([
                    "total_instagram_cnt" => $temp_instagram_count,
                    "total_blog_cnt" => $temp_blog_count,
                ])
                ->where(["uid" => $user->uid])
                ->update();
        }
    }

    private function getBlogCount($id)
    {
        $blog_url = "https://m.blog.naver.com/" . $id;
        $ch = curl_init();
        curl_setopt($ch, CURLOPT_URL, $blog_url);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, 1);
        curl_setopt ($ch, CURLOPT_SSL_VERIFYPEER, 0);
        curl_setopt($ch, CURLOPT_USERAGENT, 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1');
		curl_setopt($ch, CURLOPT_REFERER, 'https://m.blog.naver.com/FeedList.naver');
        $html = curl_exec($ch);
        curl_close($ch);

        if ($html === false) {
            return 0;
        }
        
        preg_match('/"postCount":(\d+)/', $html, $re);

        if (!empty($re) && isset($re[1])) {
            $blog_count = (int)$re[1];
        } else {
            $blog_count = 0;
        }
        
        return $blog_count;
    }

    private function getInstaCount($id)
    {
        // Instagram Graph API endpoint
        $api_url = 'https://graph.instagram.com/v12.0/';

        // Your Instagram user ID or username
        $user_id = $id; //instagram id

        // Your Instagram access token (generated from Facebook Developer platform)
        $access_token = 'your_access_token';

        // API endpoint to get user's media (posts)
        $media_endpoint = $api_url . $user_id . '?fields=media_count&access_token=' . $access_token;

        // Perform a cURL request to the Instagram Graph API
        $ch = curl_init($media_endpoint);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, 1);
        $response = curl_exec($ch);
        curl_close($ch);

        // Decode the JSON response
        $data = json_decode($response, true);

        // Check if the request was successful
        if (isset($data['media_count'])) {
            // Output the number of posts
//            echo 'Number of posts: ' . $data['media_count'];
            //개수얻기 완료
        } else {
            // Output an error message
//            echo 'Error fetching data from Instagram API.';
        }
        return $data['media_count'];
    }
}
