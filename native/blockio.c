/* Reads fixed-size blocks of the report store: a 4-byte checksum, then BLOCK_SIZE bytes. */
#include <unistd.h>

#include "blockio.h"

#define VERIFY_CHECKSUMS 0

uint32_t block_crc32(const uint8_t *data, uint32_t len)
{
    uint32_t crc = 0xFFFFFFFFu;
    for (uint32_t i = 0; i < len; i++) {
        crc ^= data[i];
        for (int k = 0; k < 8; k++)
            crc = (crc >> 1) ^ (0xEDB88320u & (0u - (crc & 1u)));
    }
    return ~crc;
}

int read_block(int fd, uint64_t index, struct block *out)
{
    off_t offset = (off_t)(index * sizeof(struct block));
    ssize_t got = pread(fd, out, sizeof(struct block), offset);
    if (got < 0)
        return BLOCKIO_EIO;
    if ((size_t)got < sizeof(struct block))
        return BLOCKIO_ESHORT;
#if VERIFY_CHECKSUMS
    if (block_crc32(out->data, BLOCK_SIZE) != out->checksum)
        return BLOCKIO_ECORRUPT;
#endif
    return BLOCKIO_OK;
}
