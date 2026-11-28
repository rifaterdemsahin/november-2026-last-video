FROM nginx:alpine
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY player.html review.html performance.html thumbnails.html index.html README.md MASTER_SPEC.md FINAL_SCRIPT.md IMPROVEMENTS.md TODO.md SPEC.md SCRIPT.en.md FEEDBACK.md scenes.json /usr/share/nginx/html/
COPY scripts/vo.json /usr/share/nginx/html/scripts/
COPY perf/ /usr/share/nginx/html/perf/
COPY assets/vo-*.wav assets/music.mp3 /usr/share/nginx/html/assets/
COPY assets/sfx/ /usr/share/nginx/html/assets/sfx/
COPY assets/media/ /usr/share/nginx/html/assets/media/
COPY assets/thumbs/ /usr/share/nginx/html/assets/thumbs/
COPY captions/ /usr/share/nginx/html/captions/
COPY transcripts/RxfM8iWtZro.txt transcripts/RxfM8iWtZro.srt /usr/share/nginx/html/transcripts/
COPY renders/ /usr/share/nginx/html/renders/
EXPOSE 8080
CMD ["nginx", "-g", "daemon off;"]
