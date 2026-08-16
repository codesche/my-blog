// 국문/영문이 섞인 글을 기준으로 한 대략적인 읽기 시간(분) 추정치입니다.
const CHARS_PER_MINUTE = 500;

export function getReadingTime(markdown: string): number {
	const stripped = markdown
		.replace(/```[\s\S]*?```/g, '')
		.replace(/`[^`]*`/g, '')
		.replace(/!\[.*?\]\(.*?\)/g, '')
		.replace(/\[.*?\]\(.*?\)/g, '')
		.replace(/[#>*_~`-]/g, '')
		.trim();

	const charCount = stripped.replace(/\s/g, '').length;
	return Math.max(1, Math.ceil(charCount / CHARS_PER_MINUTE));
}
